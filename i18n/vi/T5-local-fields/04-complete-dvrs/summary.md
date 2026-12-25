---
title: "Tóm tắt"
source: content/T5-local-fields/04-complete-dvrs/summary.md
source_hash: "935be6b9"
translator: agent
reviewed_by: ""
---

- Trên một vành định giá rời rạc đầy đủ, các phần tử nâng của một hệ sinh của $M/\pi M$ sinh ra môđun $M$ nếu $M$ tách (@lem:lcdv-generators). Vậy các tích $w_i\Pi^j$ là một cơ sở của một vành lớn hơn (@prop:lcdv-larger-ring), và một trường địa phương có đặc số $0$ là một mở rộng hữu hạn của $\mathbb{Q}_p$ có bậc $e_Kf$ (@prop:lcdv-over-qp).
- Với một trường thặng dư hoàn chỉnh có đặc số $p$, có đúng một cách chọn các đại diện có tính nhân, $[a] = \lim x_n^{p^n}$ (@thm:lcdv-teichmuller). Với một trường hữu hạn, chúng là $0$ và $q - 1$ căn của đơn vị có cấp nguyên tố cùng nhau với $p$ (@cor:lcdv-teichmuller-finite).
- Nếu $K$ và $k$ có cùng đặc số và $k$ hoàn chỉnh thì $K \cong k((t))$ (@thm:lcdv-equal-characteristic). Trong đặc số $p$, trường hệ số là duy nhất.
- Ta có $U_K/U_K^{(1)} \cong k^\times$, và $U_K^{(n)}/U_K^{(n + 1)} \cong k$ với $n \geq 1$ (@prop:lcdv-filtration).
- Lũy thừa bậc $p$ chuyển mức $n$ thành $\min(pn, n + e_K)$, trừ mức tới hạn $\frac{e_K}{p - 1}$ (@lem:lcdv-p-power). Chỉ ở mức đó mới có thể có các căn của đơn vị có cấp $p$ (@cor:lcdv-p-roots).
- Trong đặc số hỗn hợp, $\log$ là một đồng cấu trên $U_K^{(1)}$. Hạt nhân của nó là nhóm các căn của đơn vị có cấp là lũy thừa của $p$, và với $n > \frac{e_K}{p - 1}$ lôgarit là một đẳng cấu $U_K^{(n)} \to \mathfrak{m}_K^n$ có ánh xạ ngược là $\exp$ (@thm:lcdv-log-exp).
- Trong đặc số $0$, ta có $U_K^{(1)} \cong \mu_{p^r} \times \mathbb{Z}_p^d$ với $d = [K : \mathbb{Q}_p]$ (@thm:lcdv-units-zero). Trong đặc số $p$, nó là tích của một họ đếm được các bản sao của $\mathbb{Z}_p$ (@thm:lcdv-units-p).
- Nhóm các lũy thừa bậc $m$ có chỉ số $m\lvert \mu_m(K) \rvert/\lvert m \rvert_K$ trong $K^\times$ nếu đặc số không là ước của $m$ (@thm:lcdv-power-index). Có $4$ lớp bình phương khi $q$ lẻ, và $2^{d + 2}$ lớp đối với một mở rộng của $\mathbb{Q}_2$ có bậc $d$.
- Một trường địa phương là một mở rộng hữu hạn của $\mathbb{Q}_p$ hoặc là một trường $\mathbb{F}_q((t))$ (@thm:lcdv-classification).
- Khi tính chuỗi của $\log$ với $T$ số hạng, cần thêm $\log_pT$ chữ số, làm tròn xuống (@alg:lcdv-log).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $e_K$ | chỉ số phân nhánh tuyệt đối của $K$, tức là định giá của $p$ | @sec:lcdv-modules |
| $[a]$ | đại diện Teichmüller của một phần tử $a$ của trường thặng dư | @sec:lcdv-teichmuller |
| $U_K^{(n)}$ | nhóm khả nghịch bậc cao thứ $n$, gồm các phần tử khả nghịch bằng 1 modulo lũy thừa bậc $n$ của một phần tử đơn trị hóa | @sec:lcdv-filtration |
| $\log u$ | lôgarit $p$-adic của một phần tử khả nghịch chính $u$ | @sec:lcdv-logarithm |
| $\exp x$ | hàm mũ $p$-adic, tổng của các $x^n/n!$ với $x$ có định giá đủ lớn | @sec:lcdv-logarithm |
| $\mu_m(K)$ | nhóm các phần tử $x$ của $K$ với $x^m = 1$ | @sec:lcdv-powers |
