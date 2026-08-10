(function () {
  const form = document.querySelector("[data-contact-form]");
  if (!form) return;

  const isDevelopmentEnvironment = location.pathname.includes("/development/");

  const params = new URLSearchParams(location.search);
  const requestedType = params.get("type");
  const source = params.get("source") || "direct";
  const project = params.get("project") || "";
  const aliases = { engineering: "project", construction: "project", data: "consulting" };
  const normalizedType = aliases[requestedType] || requestedType || "project";
  const typeButtons = [...document.querySelectorAll("[data-inquiry-type]")];
  const stateButtons = [...document.querySelectorAll("[data-preview-state]")];
  const submitButton = form.querySelector("[data-submit-button]");
  const submitText = form.querySelector("[data-submit-text]");
  const statusBox = form.querySelector("[data-form-status]");
  const statusTitle = statusBox.querySelector("[data-status-title]");
  const statusMessage = statusBox.querySelector("[data-status-message]");
  const stateLabel = document.querySelector("[data-state-label]");

  const states = {
    default: { label: "기본 입력 상태", button: isDevelopmentEnvironment ? "개발 테스트 문의 보내기" : "문의 기능 준비 상태 확인", title: "", message: "" },
    error: { label: "입력 오류 상태", button: "오류 항목 확인", title: "입력 내용을 확인해 주세요.", message: "필수 항목과 이메일 형식을 수정하면 다음 단계로 진행할 수 있습니다." },
    loading: { label: "테스트 메일 전송 중", button: "테스트 메일 보내는 중…", title: "테스트 메일을 보내고 있습니다.", message: "중복 전송을 막기 위해 버튼을 잠시 비활성화했습니다." },
    success: { label: "개발 DB 저장·알림 완료", button: "개발 테스트 저장 완료", title: "개발용 테스트 문의를 저장했습니다.", message: "개발 DB 저장과 테스트 메일 발송이 완료됐습니다. 실제 고객 문의가 아닌 개발 검증 데이터입니다." },
    failure: { label: "전송 실패 상태 · 시뮬레이션", button: "다시 상태 확인", title: "문의가 접수되지 않은 상태입니다.", message: "입력 내용은 유지하고 재시도 방법과 승인된 대체 연락 채널을 안내해야 합니다." },
  };

  function selectType(type) {
    const selected = typeButtons.find((button) => button.dataset.inquiryType === type) || typeButtons[0];
    typeButtons.forEach((button) => {
      const active = button === selected;
      button.classList.toggle("is-active", active);
      button.setAttribute("aria-checked", String(active));
    });
    form.elements.inquiryType.value = selected.dataset.inquiryType;
  }

  function clearErrors() {
    form.querySelectorAll(".field.is-error,.privacy-field.is-error").forEach((field) => field.classList.remove("is-error"));
    form.querySelectorAll("[data-error-for]").forEach((error) => { error.textContent = ""; });
    form.querySelectorAll("[aria-invalid]").forEach((input) => input.removeAttribute("aria-invalid"));
  }

  function showValidationErrors() {
    const messages = { name: "이름을 입력해 주세요.", company: "회사명을 입력해 주세요.", email: "회신 가능한 이메일 형식을 확인해 주세요.", message: "프로젝트 상황과 필요한 지원을 입력해 주세요.", privacyConsent: "검토용 동의 상태를 확인해 주세요." };
    const invalid = [...form.elements].filter((input) => input.required && !input.validity.valid);
    invalid.forEach((input) => {
      input.setAttribute("aria-invalid", "true");
      const field = input.closest(".field,.privacy-field");
      if (field) field.classList.add("is-error");
      const error = form.querySelector(`[data-error-for="${input.name}"]`);
      if (error) error.textContent = messages[input.name] || "입력 내용을 확인해 주세요.";
    });
    return invalid;
  }

  function applyState(name, previewMode = false) {
    const state = states[name] || states.default;
    clearErrors();
    form.dataset.state = name;
    form.setAttribute("aria-busy", String(name === "loading"));
    stateLabel.textContent = state.label;
    submitText.textContent = state.button;
    submitButton.disabled = name === "loading";
    statusBox.hidden = name === "default";
    statusBox.className = `form-status form-status--${name}`;
    statusTitle.textContent = state.title;
    statusMessage.textContent = state.message;
    if (previewMode && ["loading", "success", "failure"].includes(name)) {
      stateLabel.textContent = `${state.label} · 화면 예시`;
      statusTitle.textContent = `${state.title} (화면 예시)`;
      statusMessage.textContent = "상태 디자인을 확인하기 위한 예시입니다. 이 버튼으로는 테스트 메일을 보내지 않습니다.";
    }
    stateButtons.forEach((button) => button.classList.toggle("is-active", button.dataset.previewState === name));
    if (name === "error") showValidationErrors();
  }

  typeButtons.forEach((button) => button.addEventListener("click", () => selectType(button.dataset.inquiryType)));
  stateButtons.forEach((button) => button.addEventListener("click", () => applyState(button.dataset.previewState, true)));
  form.querySelectorAll("input,textarea,select").forEach((input) => input.addEventListener("input", () => {
    input.removeAttribute("aria-invalid");
    const field = input.closest(".field,.privacy-field");
    if (field) field.classList.remove("is-error");
    const error = form.querySelector(`[data-error-for="${input.name}"]`);
    if (error) error.textContent = "";
  }));

  form.addEventListener("submit", async (event) => {
    event.preventDefault();
    clearErrors();
    const invalid = showValidationErrors();
    if (invalid.length) {
      applyState("error");
      invalid[0].focus();
      return;
    }
    if (!isDevelopmentEnvironment) {
      applyState("failure");
      stateLabel.textContent = "공개 화면 · 기능 준비 중";
      statusTitle.textContent = "현재 공개 화면에서는 문의가 접수되지 않습니다.";
      statusMessage.textContent = "화면과 입력 상태만 개발본과 동일하게 제공하고 있습니다. 서버·DB 기능은 운영 환경 승인 후 연결됩니다.";
      return;
    }
    applyState("loading");
    const payload = Object.fromEntries(new FormData(form).entries());
    payload.privacyConsent = form.elements.privacyConsent.checked;
    try {
      const response = await fetch("http://127.0.0.1:8787/api/contact", {
        method: "POST",
        headers: { "Content-Type": "application/json; charset=UTF-8" },
        body: JSON.stringify(payload)
      });
      const result = await response.json().catch(() => ({}));
      if (!response.ok || !result.ok) {
        if (result.fields) {
          Object.entries(result.fields).forEach(([name, message]) => {
            const input = form.elements[name];
            if (input) input.setAttribute("aria-invalid", "true");
            const field = input?.closest(".field,.privacy-field");
            if (field) field.classList.add("is-error");
            const error = form.querySelector(`[data-error-for="${name}"]`);
            if (error) error.textContent = message;
          });
        }
        throw new Error(result.code || "EMAIL_SEND_FAILED");
      }
      applyState("success");
      statusTitle.textContent = `개발용 테스트 문의를 저장했습니다. (${result.referenceId})`;
      if (result.code === "INQUIRY_SAVED_NOTIFICATION_FAILED") {
        stateLabel.textContent = "개발 DB 저장 완료 · 이메일 알림 지연";
        statusMessage.textContent = "문의는 개발 DB에 저장됐지만 테스트 이메일은 보내지 못했습니다. 저장된 문의는 유지됩니다.";
      }
    } catch (error) {
      applyState("failure");
      statusMessage.textContent = error.message === "SMTP_NOT_CONFIGURED"
        ? "메일 전송 설정이 아직 완료되지 않았습니다. Gmail 앱 비밀번호를 이 컴퓨터에 설정한 뒤 다시 시도해 주세요."
        : error.message === "DATABASE_NOT_CONFIGURED"
          ? "개발용 DB 연결이 아직 완료되지 않았습니다. Neon 개발 DB 설정 후 다시 시도해 주세요."
        : error.message === "DATABASE_SAVE_FAILED"
          ? "개발 DB에 저장하지 못해 접수 완료로 처리하지 않았습니다. 입력 내용은 유지됩니다."
        : error instanceof TypeError
          ? "개발용 문의 서버가 꺼져 있습니다. start-development.cmd로 개발 환경을 켠 뒤 다시 시도해 주세요."
        : "테스트 메일을 보내지 못했습니다. 입력 내용은 유지됩니다. 잠시 후 다시 시도해 주세요.";
    }
  });

  selectType(normalizedType);
  form.elements.source.value = source;
  form.elements.project.value = project;
  const sourceCard = document.querySelector("[data-source-card]");
  const generalCard = document.querySelector("[data-general-card]");
  if (source === "t301") {
    sourceCard.hidden = false;
    generalCard.hidden = true;
    sourceCard.querySelector("[data-source-project]").textContent = project || "Singapore T301 Project";
    if (!form.elements.message.value) form.elements.message.value = "Singapore T301 Project와 유사한 철도·차량기지 프로젝트 문의입니다.\n\n국가 / 공종 / 현재 단계 / 필요한 지원:\n";
  }
  applyState("default");
})();
