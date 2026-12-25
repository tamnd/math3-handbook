---
title: "Tóm tắt"
source: content/N12-spectral-theory/05-stone-theorem/summary.md
source_hash: "91d70eac"
translator: agent
reviewed_by: ""
---

- Các sự tiến hóa nhiệt và Schrödinger tự do là các hàm $e^{-tH}$ và $e^{-itH}$ của $H = -\Delta$ (@eq:ston-free-groups, @ex:ston-free-gaussian).
- $f(A)$ bị chặn đúng khi $\lVert f \rVert_{E, \infty} < \infty$, $g(f(A)) = (g \circ f)(A)$ với $f$ thực, và các giới hạn theo từng điểm có hàm trội cho các giới hạn mạnh (@prop:ston-calculus-rules). Phổ của $f(A)$ là miền giá trị cốt yếu của $f$ theo $E$ (@prop:ston-spectral-mapping).
- Với $A \ge 0$, $n$ bước Euler ẩn $(1 + \frac tn A)^{-n}$ hội tụ tới $e^{-tA}$ theo chuẩn, đều theo $t$ và $A$ (@prop:ston-euler). Một nhân tử $m(-\Delta)$ bị chặn đúng khi $m$ bị chặn ngoài một tập có độ đo Lebesgue không (@prop:ston-multiplier), và $A^s$ là một tích phân của các toán tử nhiệt (@prop:ston-fractional).
- Một nhóm unita liên tục mạnh có một toán tử sinh, định nghĩa bởi $i A x = \lim_{t \to 0} (U(t) x - x)/t$ (@def:ston-unitary-group, @def:ston-generator). Với $A$ tự liên hợp, $e^{itA}$ là một nhóm như vậy với toán tử sinh $A$ (@prop:ston-exp, @ex:ston-translations, @ex:ston-rotations).
- Định lý Stone: mọi nhóm unita liên tục mạnh là $e^{itA}$ với đúng một toán tử tự liên hợp $A$, và giải thức là biến đổi Laplace của nhóm (@thm:ston-stone, @eq:ston-resolvent-laplace).
- Một không gian con trù mật của $D(A)$ bất biến dưới $e^{itA}$ là một lõi (@thm:ston-core). Vậy $\mathcal{S}$ là một lõi của $-\Delta$ và của toán tử sinh của các phép co giãn, các phép này nhân $-\Delta$ và các thế thuần nhất với một hệ số (@prop:ston-dilation).
- Định lý Wiener: trung bình theo thời gian của $|\langle x, e^{-itA} x \rangle|^2$ dần tới tổng các bình phương của các nguyên tử của $\mu_x$ (@thm:ston-wiener). Trên $\mathcal{H}_{ac}$ các biên độ dần tới $0$ (@prop:ston-ac-decay).
- Định lý RAGE: một toán tử compact chỉ thấy các trạng thái của $\mathcal{H}_c$ trong một phần thời gian dần tới không, và các quỹ đạo trong $\mathcal{H}_{pp}$ có bao đóng compact (@thm:ston-rage). Một giếng thế có một trạng thái liên kết cho thấy cả hai dáng điệu (@ex:ston-sech-well).
- Công thức tích Trotter viết $e^{it(A + B)}$ dưới dạng giới hạn mạnh của $(e^{itA/n} e^{itB/n})^n$ khi $A + B$ tự liên hợp trên $D(A) \cap D(B)$ (@thm:ston-trotter). Sai số có bậc $1/n$, do hoán tử, và có bậc $1/n^2$ với tích đối xứng (@eq:ston-lie-error).
- Phương pháp tách bước tính $e^{-itH}$ bằng phép biến đổi Fourier nhanh, giữ nguyên chuẩn rời rạc, và có bậc $1$ hoặc $2$ (@alg:ston-split-step, @eq:ston-lie-strang). Các trung bình theo thời gian của các độ đo điểm thuần túy là các tổng của các số hạng sinc (@alg:ston-time-mean).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $e^{itA}$ | nhóm unita của một toán tử tự liên hợp $A$, tức là hàm $e^{it \lambda}$ của $A$ | @sec:ston-groups |
| $e^{-tA}$ | nửa nhóm nhiệt của một toán tử tự liên hợp dương $A$ | @sec:ston-calculus |
| $\mathcal{H}_c$ | không gian con liên tục của một toán tử tự liên hợp, tức là phần bù trực giao của $\mathcal{H}_{pp}$ | @sec:ston-rage |
