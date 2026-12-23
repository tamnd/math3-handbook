---
title: "Liên kết: Công thức số lớp"
source: content/T3-analytic-number-theory/05-primes-in-progressions/10-anpr-link-t2.md
source_hash: "149e55e0"
translator: agent
reviewed_by: ""
---

Mục này dành cho bạn đọc của T2. Các chương sau không cần mục này.

## Đặc trưng thực và trường bậc hai {#sec:anpr-t2-link link=T2}

Mục 5.4 dùng các số $r(n) = \sum_{d \mid n} \chi_D(d)$. Với một biệt thức cơ bản $D$, chúng có một ý nghĩa: $r(n)$ là số các iđêan có chuẩn $n$ trong vành các số nguyên của $K = \mathbb{Q}(\sqrt D)$. Vậy hiển nhiên $r(n) \ge 0$, và iđêan $(m)$ cho $r(m^2) \ge 1$. Hàm zeta của $K$ là $\zeta_K(s) = \zeta(s)\, L(s, \chi_D)$.

Công thức số lớp của T2 nói rằng $\zeta_K$ có một cực điểm đơn tại $s = 1$, và thặng dư tại đó là một tích các số dương. Theo cách phân tích trên, thặng dư này là $L(1, \chi_D)$. Vậy $L(1, \chi_D) > 0$. Với $D < 0$, công thức là $L(1, \chi_D) = \frac{2 \pi h}{w \sqrt{|D|}}$, với số lớp $h$ và số $w$ các căn của đơn vị trong $K$. Với $D = -4$ ta có $h = 1$ và $w = 4$, và giá trị là $\frac\pi4$. Với $D = -163$ ta có $h = 1$ và $w = 2$, và giá trị là $\frac{\pi}{\sqrt{163}} = 0.246069\ldots$

Vì $h \ge 1$ nên ta được $L(1, \chi_D) \ge \frac{\pi}{\sqrt{|D|}}$ với $D < -4$. Cận này tốt hơn cận của @thm:anpr-lower-bound một thừa số cỡ $\log |D|$.

T2 xử lý mọi đặc trưng modulo $q$ trong một bước (@thm:dzet-factorization, @cor:dzet-nonvanishing). Hàm zeta của trường $\mathbb{Q}(e^{2\pi i/q})$ là tích của các hàm $L(s, \chi)$ với các đặc trưng nguyên thủy cảm sinh ra những đặc trưng modulo $q$. Hàm này có một cực điểm đơn tại $s = 1$, và chỉ $\zeta(s)$ mới có thể cho cực điểm đó. Vậy không thừa số nào khác bằng 0. Từ đó ta được định lý Dirichlet như trong Mục 5.2 (@thm:dzet-dirichlet).
