---
title: "Tóm tắt"
source: content/A9-lie-algebras/10-enveloping-pbw/summary.md
source_hash: "744f7cf4"
translator: agent
reviewed_by: ""
---

- $U(L) = T(L)/J$ là đại số sinh bởi $L$ với quy tắc $xy - yx = [x, y]$ (@def:pbw-enveloping). Các đồng cấu $L \to A$ mở rộng ra $U(L)$ theo một cách (@thm:pbw-universal), và các $L$-môđun là các $U(L)$-môđun trái (@prop:pbw-modules).
- $U(L)$ được lọc theo độ dài của các từ, và $S(L)$ ánh xạ lên toàn bộ $\operatorname{gr} U(L)$ (@prop:pbw-surjection). Theo định lý PBW ánh xạ này là một đẳng cấu, và các đơn thức có thứ tự là một cơ sở của $U(L)$ (@thm:pbw-theorem).
- Vậy $L$ nằm trong $U(L)$ (@cor:pbw-injective), $U(L)$ không có ước của không (@cor:pbw-domain), và $\dim U_p(L) = \binom{n+p}{p}$ với $\dim L = n$.
- $U(\mathfrak{sl}_2)$ có cơ sở $f^ah^be^c$. Trên $\mathbb{C}$ tâm của nó là $\mathbb{C}[c]$ với $c = ef + fe + \tfrac12h^2$ (@prop:pbw-center-sl2). Trong đặc số $p$ các phần tử $e^p$, $f^p$ và $h^p - h$ cũng nằm trong tâm (@prop:pbw-char-p).
- Đại số bao của $\mathcal{L}(X)$ là đại số tự do $k\langle X \rangle$ (@thm:pbw-free-envelope). Với $n$ chữ cái, $\ell_m = \frac1m\sum_{d \mid m} \mu(d)n^{m/d}$ (@prop:pbw-witt).
- Một đại số Lie $\langle X \mid R \rangle$ là một thương của $\mathcal{L}(X)$, và bảng các móc trình bày $\mathfrak{sl}_2$ (@prop:pbw-sl2-presentation).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $U(L)$ | đại số bao phổ dụng của một đại số Lie $L$ | @sec:pbw-universal |
| $\iota$ | ánh xạ từ một đại số Lie đến đại số bao phổ dụng của nó | @sec:pbw-universal |
| $U_p(L)$ | không gian con của $U(L)$ sinh bởi các tích của không quá $p$ phần tử của $L$ | @sec:pbw-filtrations |
| $\operatorname{gr} A$ | đại số phân bậc liên kết của một đại số lọc $A$ | @sec:pbw-filtrations |
| $\mathcal{L}(X)$ | đại số Lie tự do trên một tập hợp $X$; với một chỉ số $m$, phần bậc $m$ của nó | @sec:pbw-free |
| $\ell_m$ | số chiều của phần bậc $m$ của đại số Lie tự do trên $n$ chữ cái | @sec:pbw-free |
