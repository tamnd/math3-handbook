---
title: "Tóm tắt"
source: content/A20-kac-moody-algebras/05-affine-loop-algebras/summary.md
source_hash: "97ef0f7e"
translator: agent
reviewed_by: ""
---

- Một mở rộng tâm của $L$ bởi $Z$ là $L \oplus_\omega Z$ với một 2-đối chu trình $\omega$, và các lớp mở rộng tương ứng với $H^2(L, Z)$ (@prop:afla-extensions). Các ánh xạ đi ra từ một đại số hoàn hảo, tương thích với các phép chiếu xuống $L$, là duy nhất (@lem:afla-perfect).
- Trên đại số vòng $L\dot{\mathfrak{g}}$, $\psi(t^m x, t^n y) = m\,\delta_{m, -n}(x \mid y)$ là một 2-đối chu trình (@lem:afla-psi). Mỗi 2-đối chu trình là $z\psi$ cộng với một đối bờ, nên $H^2(L\dot{\mathfrak{g}}, \mathbb{C})$ là một đường thẳng (@thm:afla-cohomology), và $\hat L$ là mở rộng tâm phổ dụng (@cor:afla-universal).
- Với $d = t\,\frac{d}{dt}$, $\hat{\mathfrak{g}} = \hat L \oplus \mathbb{C}d$ là $\mathfrak{g}(A)$ với ma trận $X_\ell^{(1)}$, trong đó $e_0 = tE_0$, $f_0 = t^{-1}F_0$ và $\alpha_0^\vee = K - \theta^\vee$ (@thm:afla-realization).
- Các nghiệm là các $\alpha + n\delta$ có bội $1$ và các $n\delta$ ($n \ne 0$) có bội $\ell$ (@prop:afla-roots). Dạng trên các vòng là dạng bất biến chuẩn hóa, và $K$ là phần tử tâm chính tắc (@prop:afla-form).
- Các trọng cơ bản có $\langle \Lambda_i, d \rangle = 0$. Modulo $\mathbb{C}\delta$, $P_+$ là tập các $\sum m_i\Lambda_i$ với $m_i \in \mathbb{Z}_{\ge 0}$, và $\rho = \dot\rho + h^\vee\Lambda_0$ (@prop:afla-weights).
- Các điểm bất động của $\sigma(x) = -Jx^TJ$ trên $L\mathfrak{sl}_3$, cùng với đối chu trình $\tfrac12\psi$ và $d$, thể hiện $A_2^{(2)}$ (@prop:afla-a22). Các đại số xoắn còn lại đến từ các tự đẳng cấu đồ thị (@thm:afla-twisted, chỉ phát biểu).
- Các môđun lấy giá trị $V(a)$ và các tích tensor của chúng tại các điểm khác nhau là bất khả quy (@prop:afla-evaluation). Trên mỗi môđun bất khả quy hữu hạn chiều, $K$ tác động bằng $0$ (@prop:afla-k-zero).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\dot{\mathfrak{g}}$ | đại số Lie đơn hữu hạn chiều mà ta lấy các vòng trong nó | @sec:afla-loop |
| $L\dot{\mathfrak{g}}$ | đại số vòng của đại số đơn | @sec:afla-loop |
| $\psi$ | đối chu trình thặng dư của đại số vòng | @sec:afla-loop |
| $H^2(L, Z)$ | các 2-đối chu trình modulo các đối bờ | @sec:afla-extensions |
| $\hat L$ | mở rộng tâm của đại số vòng bởi đối chu trình thặng dư | @sec:afla-loop |
| $K$ | phần tử tâm của mở rộng của đại số vòng | @sec:afla-loop |
| $\hat{\mathfrak{g}}$ | đại số Lie afin, có thêm phép suy dẫn | @sec:afla-realization |
| $d$ | phép suy dẫn bậc của đại số vòng | @sec:afla-realization |
| $\Lambda_i$ | các trọng cơ bản của một đại số afin | @sec:afla-weights |
| $L(\dot{\mathfrak{g}}, \sigma)$ | đại số vòng xoắn của một tự đẳng cấu | @sec:afla-twisted |
| $\mathfrak{s}$ | đại số con Heisenberg thuần nhất | @sec:afla-heisenberg |
| $V(a)$ | môđun lấy giá trị tại một điểm | @sec:afla-heisenberg |
