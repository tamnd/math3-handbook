---
title: Tóm tắt
source: content/A2-advanced-linear-algebra/08-complex-inner-products/summary.md
source_hash: "a88b26e3"
translator: agent
reviewed_by: ""
---

- Một tích trong Hermite tuyến tính ở vị trí thứ hai, đối xứng liên hợp và dương. Trên $\mathbb{C}^n$ nó là $\langle z, w \rangle = z^*w$.
- Chuyển vị liên hợp $A^*$ chuyển một ma trận sang phía bên kia của tích trong: $\langle Az, w \rangle = \langle z, A^*w \rangle$, và $(AB)^* = B^*A^*$.
- $\lVert u + v \rVert^2 = \lVert u \rVert^2 + 2\operatorname{Re}\langle u, v \rangle + \lVert v \rVert^2$. Bất đẳng thức Cauchy-Schwarz đúng, và đẳng thức phân cực cho tích trong từ bốn độ dài.
- Trong một cơ sở trực chuẩn các tọa độ của $v$ là $\langle e_k, v \rangle$, với vectơ cơ sở ở vị trí thứ nhất. Quá trình Gram-Schmidt trên $\mathbb{C}$ cần hệ số $\langle q_k, a_j \rangle$ theo đúng thứ tự này.
- Riesz: trên một không gian hữu hạn chiều mỗi phiếm hàm tuyến tính có dạng $\varphi(v) = \langle u, v \rangle$ với đúng một vectơ $u$, và ánh xạ $\varphi \mapsto u$ là tuyến tính liên hợp.
- Toán tử liên hợp $T^* : W \to V$ của $T : V \to W$ thỏa mãn $\langle T^*w, v \rangle = \langle w, Tv \rangle$. Trong các cơ sở trực chuẩn ma trận của nó là chuyển vị liên hợp, và $\ker T^* = (\operatorname{range} T)^{\perp}$.
- Một toán tử là unita khi nó giữ nguyên tích trong, tức là khi $U^*U = I$. Các trị riêng của nó nằm trên đường tròn đơn vị.
- Một toán tử tự liên hợp $T = T^*$ có các giá trị $\langle v, Tv \rangle$ thực, các trị riêng thực và các vectơ riêng trực giao. Mỗi toán tử tách thành $T = A + iB$ với $A$ và $B$ tự liên hợp.
- Các hệ số Fourier $c_k = \langle e_k, f \rangle$ cho tổng Fourier $S_Nf$, một phép chiếu trực giao, và $\sum |c_k|^2 \le \lVert f \rVert^2$.
- Các vectơ Fourier $f_k(j) = \omega^{jk}/\sqrt N$ lập thành một cơ sở trực chuẩn của $\mathbb{C}^N$, và biến đổi Fourier rời rạc $X = U^*x$ cho các tọa độ trong cơ sở đó. Nó là unita.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\langle u, v \rangle$ | tích trong Hermite, tuyến tính ở vị trí thứ hai | @sec:cip-hermitian |
| $\lVert v \rVert$ | độ dài của một vectơ, $\sqrt{\langle v, v \rangle}$ | @sec:cip-hermitian |
| $A^{*}$ | chuyển vị liên hợp của một ma trận | @sec:cip-hermitian |
| $T^{*}$ | toán tử liên hợp của một ánh xạ tuyến tính | @sec:cip-adjoint |
| $\omega$ | căn của đơn vị $e^{2\pi i/N}$ của cơ sở Fourier | @sec:cip-fourier |
