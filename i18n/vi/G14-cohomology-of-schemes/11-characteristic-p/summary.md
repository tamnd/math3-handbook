---
title: "Tóm tắt"
source: content/G14-cohomology-of-schemes/11-characteristic-p/summary.md
source_hash: "0f9fcfee"
translator: agent
reviewed_by: ""
---

- Trong đặc số $p$, vi phân là tuyến tính trên các lũy thừa bậc $p$. Vậy $F_\ast\Omega^\bullet_X$ là một phức các $\mathcal{O}_{X'}$-môđun, với cấu xạ Frobenius tương đối $F : X \to X'$ (@def:dgen-frobenius, @lem:dgen-twist).
- Với $X$ trơn trên một trường bất kỳ có đặc số $p$, các bó đối đồng điều của phức này là các bó $\Omega^i_{X'}$. Đẳng cấu này gửi $dy'$ đến lớp của $y^{p-1}\,dy$ (@thm:dgen-cartier).
- Với $y^2 = f(x)$, hệ số $c$ của $x^{p-1}$ trong $f^{(p-1)/2}$ mô tả ánh xạ Frobenius trên $H^1(E, \mathcal{O}_E)$ và ánh xạ $C$ trên $dx/y$. Trên $\mathbb{F}_p$, số điểm là $1 - c$ modulo $p$ (@prop:dgen-hasse).
- Vành $W_2(k)$ có quan hệ với một trường hoàn chỉnh $k$ giống như $\mathbb{Z}/p^2$ với $\mathbb{F}_p$ (@lem:dgen-witt). Một phép nâng của cấu xạ Frobenius modulo $p^2$ có vi phân chia hết cho $p$. Hai phép nâng cho ta các ánh xạ khác nhau một hạng tử khớp (@lem:dgen-frobenius-lift).
- Cho $X$ trơn có số chiều nhỏ hơn $p$, với một phép nâng lên $W_2(k)$. Khi đó $F_\ast\Omega^\bullet_X$ đẳng cấu với $\bigoplus_i \Omega^i_{X'}[-i]$ trong phạm trù dẫn xuất (@thm:dgen-deligne-illusie). Với $X$ riêng, dãy phổ suy biến (@cor:dgen-degeneration-p).
- Trong đặc số $0$, dãy phổ suy biến với mọi lược đồ riêng trơn (@thm:dgen-degeneration). Chứng minh dùng một mô hình trên một vành kiểu hữu hạn trên $\mathbb{Z}$ và một thớ đóng (@lem:dgen-model, @lem:dgen-generic).
- Với $\mathcal{L}$ dồi dào trên một lược đồ xạ ảnh trơn $X$ có số chiều $n$, ta có $H^j(X, \Omega^i_X \otimes \mathcal{L}) = 0$ khi $i + j > n$. Điều này đúng trong đặc số $0$, và đúng trong đặc số $p > n$ nếu $X$ có một phép nâng (@thm:dgen-vanishing).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $X'$ | lược đồ xoắn của $X$ | @sec:dgen-cartier |
| $F$, $W$ | cấu xạ Frobenius tương đối $X \to X'$, và phép chiếu $X' \to X$ | @sec:dgen-cartier |
| $C^{-1}$, $C$ | đẳng cấu Cartier và nghịch đảo của nó | @sec:dgen-cartier |
| $P$ | đa thức $\frac{1}{p}\bigl((x + y)^p - x^p - y^p\bigr)$ | @sec:dgen-cartier |
| $c$ | hệ số của $x^{p-1}$ trong $f(x)^{(p-1)/2}$ | @sec:dgen-cartier |
| $W_2(k)$, $\sigma$ | vành các vectơ Witt cắt cụt độ dài hai, và tự đẳng cấu Frobenius của nó | @sec:dgen-deligne-illusie |
| $\tilde{X}$ | một phép nâng của $X$ lên $W_2(k)$ | @sec:dgen-deligne-illusie |
| $G$, $u$ | một phép nâng Frobenius, và hàm với $G(\tilde{y}) = \tilde{y}^p + p\,u(\tilde{y})$ | @sec:dgen-deligne-illusie |
| $f_\lambda$, $h_{\lambda\mu}$ | vi phân của $G_\lambda$ sau khi chia cho $p$, và ánh xạ với $f_\mu - f_\lambda = d \circ h_{\lambda\mu}$ | @sec:dgen-deligne-illusie |
| $\varphi$, $\Phi^i$ | đối chu trình của các $f_\lambda$ và $h_{\lambda\mu}$, và các lũy thừa của nó chia cho $i!$ | @sec:dgen-deligne-illusie |
| $X_R$, $\mathcal{L}_R$ | một mô hình của $X$ và của $\mathcal{L}$ trên một vành $R$ kiểu hữu hạn trên $\mathbb{Z}$ | @sec:dgen-degeneration |
