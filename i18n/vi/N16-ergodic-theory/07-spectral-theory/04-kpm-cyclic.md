---
title: "Toán tử dưới dạng một phép nhân"
source: content/N16-ergodic-theory/07-spectral-theory/04-kpm-cyclic.md
source_hash: "4de2c1c7"
translator: agent
reviewed_by: ""
---

Trong mục này $U$ là một toán tử unita của một không gian Hilbert $H$. Với một hệ trên một không gian chuẩn, điều này có nghĩa là $T$ khả nghịch (@prop:mps-koopman). Ta bắt đầu với một vectơ và mọi ảnh của nó.

::: definition def:kpm-cyclic (Không gian con cyclic)
Cho $U$ là unita trên $H$ và $f \in H$. **Không gian con cyclic của toán tử unita** $U$ mà $f$ sinh ra là bao tuyến tính đóng $Z(f)$ của các vectơ $U^n f$ với $n \in \mathbb{Z}$.
:::

::: proposition prop:kpm-cyclic (Một không gian con cyclic)
Cho $U$ là unita trên $H$ và $f \in H$. Có đúng một ánh xạ unita $W : Z(f) \to L^2(\mathbb{T}, \sigma_f)$ sao cho $W(U^n f) = e_n$ với mọi $n \in \mathbb{Z}$. Nó thỏa mãn $W U W^{-1} \varphi = e_1 \varphi$ với $\varphi \in L^2(\sigma_f)$. Nếu $h \in Z(f)$ và $\varphi = Wh$, thì $\sigma_h$ có mật độ $\lvert \varphi \rvert^2$ đối với $\sigma_f$.
:::

::: proof
Với $j, k \in \mathbb{Z}$ ta có $\langle U^j f, U^k f \rangle = \hat\sigma_f(j - k) = \int e_j \overline{e_k} \, d\sigma_f$. Vậy ánh xạ $\sum c_j U^j f \mapsto \sum c_j e_j$ được xác định tốt trên các tổng hữu hạn và bảo toàn chuẩn, và nó mở rộng thành đúng một phép đẳng cự $W$ trên $Z(f)$. Ảnh của nó đóng và chứa mọi đa thức lượng giác. Các đa thức này trù mật đều trong $C(\mathbb{T})$ (@cor:sw-trigonometric), và không gian này trù mật trong $L^2(\sigma_f)$ (@thm:rmk-cc-dense). Vậy $W$ là toàn ánh.

Ta có $W U (U^n f) = e_{n+1} = e_1 \cdot W(U^n f)$, và theo tính tuyến tính và tính liên tục $WUh = e_1 Wh$ với mỗi $h \in Z(f)$. Khi đó $\langle U^n h, h \rangle = \int e_n \lvert \varphi \rvert^2 \, d\sigma_f$, và đây là khẳng định cuối.
:::

Trong @fig:kpm-cyclic, các tích trong ở hai bên bằng nhau. Nếu $U$ chỉ là một phép đẳng cự, chứng minh này đúng cho các $U^n f$ với $n \ge 0$. Khi đó ảnh là bao tuyến tính đóng của các $e_n$ với $n \ge 0$, và nó có thể nhỏ hơn $L^2(\sigma_f)$.

::: figure fig:kpm-cyclic {fig=n16-kpm-cyclic width=0.95}
Ánh xạ $W$ cho hàm $f = 1_{[1]} - \frac16$ trên phép dịch Markov trong @ex:kpm-markov. Trái: các giá trị của $f$, $Uf$ và $U^2f$ dọc theo một đường đi. Phải: các ảnh $1$, $e_1$ và $e_2$ của chúng trong $L^2(\sigma_f)$ (phần thực), với mật độ của $\sigma_f$ màu xám.
:::

## Nhiều vectơ

Nhắc lại rằng $\nu \ll \sigma$ có nghĩa là mỗi tập không của $\sigma$ là một tập không của $\nu$, và $\nu \perp \sigma$ có nghĩa là $\nu(\mathbb{T} \setminus B) = \sigma(B) = 0$ với một tập Borel $B$ nào đó.

::: lemma lem:kpm-sums (Các không gian con cyclic trực giao)
Cho $U$ là unita trên $H$ và cho $f, g \in H$ với $g \perp Z(f)$.

1. Ta có $Z(f) \perp Z(g)$ và $\sigma_{f+g} = \sigma_f + \sigma_g$. Tương tự, $\sigma_h = \sum_j \sigma_{h_j}$ nếu $h = \sum_j h_j$ hội tụ và các không gian $Z(h_j)$ đôi một trực giao.
2. Nếu $\sigma_f \perp \sigma_g$, thì $Z(f + g) = Z(f) \oplus Z(g)$.
:::

::: proof
1. Ta có $\langle U^j f, U^k g \rangle = \langle U^{j-k}f, g \rangle = 0$. Vậy các số hạng chéo trong $\langle U^n h, h \rangle$ bằng $0$, và $\langle U^n h, h \rangle = \sum_j \langle U^n h_j, h_j \rangle$. Các khối lượng $\lVert h_j \rVert^2$ có tổng $\lVert h \rVert^2$, nên $\sum_j \sigma_{h_j}$ là một độ đo hữu hạn có cùng các hệ số với $\sigma_h$.
2. Gọi $W_f$ và $W_g$ là các ánh xạ trong @prop:kpm-cyclic. Với $\varphi \in L^2(\sigma_f + \sigma_g)$ đặt $V\varphi = W_f^{-1}\varphi + W_g^{-1}\varphi$. Khi đó $\lVert V\varphi \rVert^2 = \int \lvert \varphi \rvert^2 \, d\sigma_f + \int \lvert \varphi \rvert^2 \, d\sigma_g$, nên $V$ là một phép đẳng cự. Nó đưa $e_n$ tới $U^n(f + g)$, nên ảnh của nó là $Z(f + g)$. Chọn $B$ với $\sigma_f(\mathbb{T} \setminus B) = \sigma_g(B) = 0$. Khi đó $V1_B = f$. Vậy $Z(f + g)$ chứa $f$ và $g$, và do đó chứa $Z(f) \oplus Z(g)$. Bao hàm thức kia đúng vì $f + g \in Z(f) \oplus Z(g)$.
:::

::: definition def:kpm-maximal (Kiểu phổ tối đại)
Cho $U$ là unita trên $H$. Một vectơ $f \in H$ có kiểu tối đại nếu $\sigma_h \ll \sigma_f$ với mọi $h \in H$. Khi đó **kiểu phổ tối đại** của $U$ là lớp các độ đo trên $\mathbb{T}$ có cùng các tập không với $\sigma_f$.
:::

Lớp này như nhau với mọi vectơ có kiểu tối đại.

::: lemma lem:kpm-maximal (Các vectơ có kiểu tối đại)
Cho $U$ là unita trên một không gian Hilbert khả li $H$. Với mỗi $h \in H$ có một vectơ $f$ có kiểu tối đại với $h \in Z(f)$.
:::

::: proof
*Một vectơ.* Cho $d_1, d_2, \dots$ trù mật trong $H$. Đặt $h_1 = d_1$, và với $j \ge 2$ lấy $h_j$ là $d_j$ trừ đi hình chiếu của nó lên $K_j = Z(h_1) \oplus \dots \oplus Z(h_{j-1})$. Các không gian $Z(h_j)$ đôi một trực giao theo @lem:kpm-sums. Tổng của tất cả các không gian này chứa mỗi $d_j$, nên bao đóng của nó là $H$. Chọn các số $c_j > 0$ sao cho $f_0 = \sum c_j h_j$ hội tụ. Cho $h = \sum k_j$ với $k_j \in Z(h_j)$. Theo @lem:kpm-sums và @prop:kpm-cyclic ta có $\sigma_h = \sum \sigma_{k_j}$ với $\sigma_{k_j} \ll \sigma_{h_j}$, và $\sigma_{f_0} = \sum c_j^2 \sigma_{h_j}$. Vậy $\sigma_h \ll \sigma_{f_0}$.

*Với một $h$ cho trước.* Viết $f_0 = p + g$ với $p \in Z(h)$ và $g \perp Z(h)$. Theo @thm:radn-lebesgue-decomposition có một tập Borel $B$ với $\sigma_h(B) = 0$ sao cho $1_{\mathbb{T} \setminus B} \, \sigma_g \ll \sigma_h$. Gọi $g' \in Z(g)$ là vectơ có ảnh trong $L^2(\sigma_g)$ là $1_B$, khi đó $\sigma_{g'} = 1_B \, \sigma_g$. Đặt $f = h + g'$. Các độ đo $\sigma_h$ và $\sigma_{g'}$ kỳ dị lẫn nhau, nên $h \in Z(f)$ theo phần 2 của @lem:kpm-sums. Theo phần 1, $\sigma_f = \sigma_h + 1_B \, \sigma_g$. Một tập không của $\sigma_f$ là một tập không của $\sigma_h$, nên cũng là một tập không của $\sigma_p$ và của $1_{\mathbb{T} \setminus B} \, \sigma_g$. Nó cũng là một tập không của $1_B \, \sigma_g$. Vậy nó là một tập không của $\sigma_{f_0} = \sigma_p + \sigma_g$. Do đó $f$ có kiểu tối đại.
:::

::: theorem thm:kpm-spectral-theorem (Các toán tử unita dưới dạng phép nhân)
Cho $U$ là một toán tử unita của một không gian Hilbert khả li $H \ne 0$. Có các vectơ $f_1, f_2, \dots$ trong $H$, trong đó một số vectơ có thể bằng $0$, với
$$ H = Z(f_1) \oplus Z(f_2) \oplus \cdots , \qquad \sigma_{f_1} \gg \sigma_{f_2} \gg \sigma_{f_3} \gg \cdots . $$ {#eq:kpm-spectral-theorem}
Vậy $U$ tương đương unita với toán tử $(\varphi_n) \mapsto (e_1 \varphi_n)$ trên $\bigoplus_n L^2(\mathbb{T}, \sigma_{f_n})$.
:::

::: proof
Cho $d_1, d_2, \dots$ trù mật trong $H$ và đặt $H_1 = H$. Giả sử ta đã có $f_1, \dots, f_{n-1}$ với các không gian con cyclic đôi một trực giao. Gọi $H_n$ là phần bù trực giao của $Z(f_1) \oplus \dots \oplus Z(f_{n-1})$. Các toán tử $U$ và $U^{-1}$ đưa không gian này vào chính nó, nên $U$ là unita trên $H_n$. Gọi $P_n$ là phép chiếu lên $H_n$. Theo @lem:kpm-maximal cho $H_n$ và vectơ $P_n d_n$, có một $f_n \in H_n$ có kiểu tối đại trong $H_n$ với $P_n d_n \in Z(f_n)$.

Vectơ $d_n - P_n d_n$ nằm trong $Z(f_1) \oplus \dots \oplus Z(f_{n-1})$, và $P_n d_n$ nằm trong $Z(f_n)$. Vậy tổng đóng của mọi $Z(f_n)$ chứa mỗi $d_n$, và nó là $H$. Vectơ $f_{n+1}$ nằm trong $H_{n+1} \subseteq H_n$, và $f_n$ có kiểu tối đại trong $H_n$. Vậy $\sigma_{f_{n+1}} \ll \sigma_{f_n}$. Khẳng định cuối là @prop:kpm-cyclic cho mỗi $f_n$.
:::

Các lớp của các độ đo $\sigma_{f_n}$ chỉ phụ thuộc vào $U$. Chương 2 trong cuốn sách của Queffélec có một chứng minh [@queffelec2010], và không chứng minh nào của chương này dùng điều đó. Vậy hai toán tử unita là tương đương unita khi và chỉ khi các danh sách lớp của chúng trùng nhau. Với chiều ngược lại, cho $\sigma$ và $\tau$ có cùng các tập không. Phép nhân với căn bậc hai của mật độ $\frac{d\sigma}{d\tau}$ là một ánh xạ unita từ $L^2(\sigma)$ đến $L^2(\tau)$, và nó giao hoán với phép nhân với $e_1$. Định lý áp dụng được cho mỗi hệ chuẩn khả nghịch, vì khi đó $L^2(\mu)$ khả li (@thm:rmk-cc-dense, @cor:sw-separable).

::: example ex:kpm-rotation-spectrum (Các phép quay)
Cho $\alpha$ là số vô tỉ và $f = \sum_k 2^{-\lvert k \rvert} e_k$. Khi đó $\sigma_f = \sum_k 4^{-\lvert k \rvert} \delta_{k\alpha}$, và các điểm $k\alpha$ đôi một khác nhau. Hàm chỉ thị của điểm $k\alpha$ trong $L^2(\sigma_f)$ ứng với $2^{-\lvert k \rvert}e_k$, nên một không gian con cyclic là đủ: $Z(f) = L^2(\mathbb{T})$. Với $\alpha = \frac14$ các trị riêng $1, i, -1, -i$ có các không gian riêng với số chiều vô hạn. Khi đó mọi $\sigma_{f_n}$ có cùng các tập không với $\delta_0 + \delta_{1/4} + \delta_{1/2} + \delta_{3/4}$.
:::

::: check chk:kpm-cyclic
1. Cho $H = \mathbb{C}^2$ và $U = \begin{pmatrix} 1 & 0 \\ 0 & -1 \end{pmatrix}$. Tìm một vectơ $f$ với $Z(f) = H$ và độ đo $\sigma_f$ của nó.
2. Có một vectơ như vậy cho $U = 1$ trên $\mathbb{C}^2$ không? Hãy nêu các độ đo trong @thm:kpm-spectral-theorem.
3. Chứng minh của @thm:kpm-spectral-theorem dùng tính khả li của $H$ ở đâu?
:::
