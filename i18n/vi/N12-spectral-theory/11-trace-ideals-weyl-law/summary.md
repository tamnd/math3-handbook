---
title: "Tóm tắt"
source: content/N12-spectral-theory/11-trace-ideals-weyl-law/summary.md
source_hash: "ae2c4fe2"
translator: agent
reviewed_by: ""
---

- Vết nhiệt của một hình vuông cho ta nghe ra diện tích và chu vi của nó (@ex:trid-square-trace).
- Lớp $\mathcal{S}_p$ là tập các toán tử compact có $\sum_n s_n^p < \infty$ (@def:trid-schatten). Bất đẳng thức Ky Fan làm cho nó thành một iđêan định chuẩn (@thm:trid-ideal), và bất đẳng thức Horn cho bất đẳng thức Hölder (@thm:trid-holder).
- Vết không phụ thuộc vào cơ sở (@prop:trid-trace), và các đối ngẫu của $\mathcal{S}_p$, $\mathcal{S}_1$ và các toán tử compact lần lượt là $\mathcal{S}_q$, $B(\mathcal{H})$ và $\mathcal{S}_1$ (@thm:trid-duality).
- Ta có $\lVert f(x) T_g \rVert_{\mathcal{S}_2} = \lVert f \rVert_2 \lVert g \rVert_2$ (@prop:trid-kss-two), và bất đẳng thức Kato-Seiler-Simon mở rộng điều này cho $p \ge 2$ (@thm:trid-kss).
- Nguyên lý Birman-Schwinger (@thm:trid-birman-schwinger) chặn số trạng thái liên kết trong $\mathbb{R}^3$ bởi $\lVert V \rVert_R^2/(16\pi^2)$ (@cor:trid-bs-bound).
- Ta có $(4\pi t)^{n/2} \operatorname{tr} e^{t\Delta_U} \le |U|$ (@prop:trid-heat-upper), với sai số $O(\sqrt t)$ khi lớp sát biên mỏng (@thm:trid-heat-trace).
- Định lý Karamata (@thm:trid-karamata) biến kết quả này thành định luật Weyl cho mọi tập mở có độ đo hữu hạn (@thm:trid-weyl-law).
- Bổ đề bồn tắm cho bất đẳng thức Berezin-Li-Yau (@thm:trid-li-yau).
- Phép khớp vết nhiệt của hình tròn tìm lại được diện tích và chu vi của nó (@alg:trid-heat-fit).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $s_n(A)$ | giá trị kỳ dị thứ $n$ của $A$ | @sec:trid-schatten |
| $\mathcal{S}_p$ | lớp Schatten, với chuẩn của nó | @sec:trid-schatten |
| $\operatorname{tr} A$ | vết của $A \in \mathcal{S}_1$ | @sec:trid-trace |
| $T_g$ | nhân tử Fourier với ký hiệu $g$ | @sec:trid-kss |
| $W$, $K_E$ | hàm $\lvert V \rvert^{1/2}$ và toán tử $W R_E W$ | @sec:trid-birman-schwinger |
| $\lVert V \rVert_R$ | chuẩn Rollnik của $V$ | @sec:trid-birman-schwinger |
| $N(\lambda)$ | hàm đếm trị riêng $N(\lambda, -\Delta_U)$ của Chương 9 | @sec:trid-heat-trace |
| $p_I(t, x, y)$ | nhân nhiệt Dirichlet của khoảng $I$ | @sec:trid-heat-trace |
| $d(x)$ | khoảng cách từ $x$ tới phần bù của $U$ | @sec:trid-heat-trace |
| $\omega_n$ | thể tích của hình cầu đơn vị trong $\mathbb{R}^n$ | @sec:trid-weyl |
| $j_{m,k}$ | không điểm dương thứ $k$ của $J_m$ | @sec:trid-computing |
