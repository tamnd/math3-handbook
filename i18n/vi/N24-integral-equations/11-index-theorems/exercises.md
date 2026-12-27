---
title: "Bài tập"
source: content/N24-integral-equations/11-index-theorems/exercises.md
source_hash: "9fe06258"
translator: agent
reviewed_by: ""
---

::: exercise exr:gkrn-cubic {level=1}
Cho $a(z) = z^3 - 8z$. Chỉ ra rằng $T(a)$ là một toán tử Fredholm trên $H^2$, và tìm chỉ số của nó từ các không điểm của $a$.
:::

::: exercise exr:gkrn-null-vector {level=1}
Cho $a(z) = \frac1z - \frac12$.

1. Viết $T(a) f = 0$ thành một phương trình cho các hệ số $f_0, f_1, \dots$, và tìm mọi vectơ của hạt nhân trong $H^2$.
2. Toán tử $T(a)$ có phải là toàn ánh không?
:::

::: exercise exr:gkrn-shift-spectrum {level=1}
1. Tìm phổ của toán tử dịch phải $T(z)$. Những điểm nào của phổ là trị riêng của $T(z)$, và những số nào là trị riêng của toán tử liên hợp?
2. Với những $\lambda$ nào thì $T(z) - \lambda$ là một toán tử Fredholm, và chỉ số của nó là bao nhiêu?
:::

::: exercise exr:gkrn-real-symbol {level=1}
Cho $a \in C(\mathbb{T})$ là hàm thực. Chỉ ra rằng $T(a)$ là một toán tử Fredholm khi và chỉ khi nó khả nghịch, và điều này xảy ra khi và chỉ khi $a$ không có không điểm.
:::

::: exercise exr:gkrn-two-inverses {level=2}
Cho $A$, $B_1$ và $B_2$ là các toán tử bị chặn trên một không gian Banach sao cho $I - B_1 A$ và $I - A B_2$ compact.

1. Chỉ ra rằng $B_1 - B_2$ compact.
2. Chỉ ra rằng $I - A B_1$ và $I - B_2 A$ cũng compact.
3. Cho $B_1 A = I$ và $A B_2 = I$. Bạn được gì từ chứng minh của phần 1?
:::

::: exercise exr:gkrn-polynomial {level=2}
Cho $p \ne 0$ là một đa thức không có không điểm trên $\mathbb{T}$. Gọi $w_1, \dots, w_m$ là các không điểm của nó trong đĩa đơn vị mở, mỗi không điểm được viết lặp lại theo bội của nó.

1. Chỉ ra rằng chỉ số của $T(p)$ là $-m$ mà không dùng định lý của Gohberg và Krein. Hãy phân tích $p$ thành nhân tử và dùng chỉ số của một tích.
2. Những hàm $g \in H^2$ nào thuộc ảnh của $T(p)$?
:::

::: exercise exr:gkrn-winding {level=2}
Cho $a(z) = z + 2z^{-1}$.

1. Tìm số vòng quấn của đường cong $a(e^{it}) = e^{it} + 2e^{-it}$ quanh 0 mà không vẽ hình.
2. Tìm chỉ số của $T(a)$ và mọi vectơ của hạt nhân.
3. Câu trả lời thay đổi thế nào với $a(z) = 2z + z^{-1}$?
:::

::: exercise exr:gkrn-compact-change {level=2}
Cho $a \in C(\mathbb{T})$.

1. Tìm một toán tử compact $K$ sao cho $T(1) + K$ có chỉ số 0 nhưng không khả nghịch.
2. Cho $T(a)$ khả nghịch. Tìm một toán tử $K$ có hạng 1 sao cho $T(a) + K$ không khả nghịch.
3. Vậy bổ đề Coburn sai với $T(a) + K$. Bước nào trong chứng minh của bổ đề không còn đúng?
:::

::: exercise exr:gkrn-essential {level=2}
Cho $a \in C(\mathbb{T})$, và cho $K$ là một toán tử compact trên $H^2$.

1. Tìm phổ cốt yếu của $T(a) + K$.
2. Ta có thể loại những điểm nào của phổ của $T(a)$ ra khỏi phổ bằng cách cộng thêm một toán tử compact? So sánh với trường hợp một điểm có $\operatorname{wind}(a - \lambda) = 1$.
:::

::: exercise exr:gkrn-direct-sum {level=2}
Cho $A_1 \in B(H_1)$ và $A_2 \in B(H_2)$, và đặt $A(x_1, x_2) = (A_1 x_1, A_2 x_2)$ trên $H_1 \oplus H_2$. Chỉ ra rằng $A$ là một toán tử Fredholm khi và chỉ khi cả $A_1$ và $A_2$ đều là toán tử Fredholm, và khi đó chỉ số của $A$ là tổng của hai chỉ số.
:::

::: exercise exr:gkrn-trace-shift {level=2}
Cho $A = T(z)$ và $B = T(z^{-1})$, và gọi $E_{jk}$ là toán tử mà ma trận có đúng một phần tử 1, ở hàng $j$ và cột $k$, còn các phần tử khác bằng 0.

1. Tính hai vết trong @eq:gkrn-trace-formula và hiệu của chúng.
2. Tính các số này với $B + E_{01}$ thay cho $B$.
3. Cho $F$ có hạng hữu hạn. Hai vết thay đổi thế nào nếu $B + F$ thay cho $B$?
:::

::: exercise exr:gkrn-rational {level=2}
Cho $\sigma$ là một hàm hữu tỉ không có không điểm và cực điểm trên $\mathbb{R}$, và giả sử $\sigma(\infty)$ hữu hạn và khác 0.

1. Chỉ ra rằng chỉ số của $W_\sigma$ trên $L^2(0, \infty)$ là số cực điểm của $\sigma$ trong nửa mặt phẳng trên trừ đi số không điểm ở đó, tính cả bội.
2. Tìm chỉ số với $\sigma(\omega) = \frac{(\omega - 2i)(\omega - 3i)}{(\omega + i)^2}$ và với $\sigma(\omega) = \frac{\omega^2 + 4}{\omega^2 + 1}$.
:::

::: exercise exr:gkrn-scalar-plus-compact {level=3}
1. Cho $a \in L^\infty(\mathbb{T})$, và giả sử $T(a) = \lambda I + K$ với $\lambda \in \mathbb{C}$ và một toán tử compact $K$. Chỉ ra rằng $a = \lambda$ hầu khắp nơi và $K = 0$.
2. Cho $a \in C(\mathbb{T})$ không phải là hàm hằng. Chỉ ra rằng phổ của $T(a) + K$ là một tập không đếm được với mỗi toán tử compact $K$. So sánh với phổ của một toán tử compact.
:::

::: exercise exr:gkrn-only-b {level=3}
Cho $\Gamma = \mathbb{T}$, $a = 0$ và $b(t) = t$, tức là $(A\varphi)(t) = t \, (S\varphi)(t)$ trên $L^2(\mathbb{T})$.

1. Tìm chỉ số của $A$ từ định lý Noether. Tìm nghịch đảo của $A$.
2. Cho $A' \varphi = S(t\varphi)$. Tính $A - A'$ trên các lũy thừa $t^k$, $k \in \mathbb{Z}$. Hạng của $A - A'$ là bao nhiêu?
:::

::: exercise exr:gkrn-touching {level=3}
Cho $\Gamma = \mathbb{T}$, cho $a, b \in C(\mathbb{T})$, và giả sử $a(\tau)^2 = b(\tau)^2$ tại một điểm $\tau \in \mathbb{T}$. Bài tập này chỉ ra, không dùng các hàm thử được dịch chuyển, rằng $A = aI + bS$ không phải là một toán tử Fredholm trên $L^2(\mathbb{T})$.

1. Đặt $g_n(z) = \big( \frac{1 + \overline{\tau} z}{2} \big)^n$ và $f_n = g_n / \lVert g_n \rVert_2$. Chỉ ra rằng $\int_{|z - \tau| \ge \delta} |f_n|^2 \, dm \to 0$ với mỗi $\delta > 0$, và rằng $f_n$ hội tụ yếu tới 0.
2. Cho $a(\tau) + b(\tau) = 0$. Chỉ ra rằng $\lVert A f_n \rVert_2 \to 0$, và rằng $A$ không phải là một toán tử Fredholm.
3. Xét trường hợp $a(\tau) - b(\tau) = 0$ với $h_n = z^{-1} \, \overline{f_n}$.
:::

::: exercise exr:gkrn-triangular {level=3}
Cho $a$ là một ký hiệu ma trận cỡ $N$ có dạng tam giác trên, và giả sử các phần tử trên đường chéo $a_{11}, \dots, a_{NN}$ không có không điểm trên $\mathbb{T}$. Không dùng @thm:gkrn-matrix, hãy chỉ ra rằng $T(a)$ là một toán tử Fredholm trên $H^2_N$ với
$$ \operatorname{ind} T(a) = -\sum_{j=1}^N \operatorname{wind} a_{jj} . $$
:::

::: exercise exr:gkrn-finite-section {level=4}
Giả sử $a \in C(\mathbb{T})$ không có không điểm trên $\mathbb{T}$, và giả sử $\operatorname{wind} a = 0$. Gọi $P_n$ là phép chiếu của $H^2$ lên không gian sinh bởi $1, z, \dots, z^{n-1}$, và đặt $Q_n = I - P_n$. Ma trận $T_n(a)$ là toán tử $P_n T(a) P_n$ trên ảnh của $P_n$. Bài tập này chỉ ra rằng có các số $n_0$ và $M$ sao cho $T_n(a)$ khả nghịch với $\lVert T_n(a)^{-1} \rVert \le M$ với mọi $n \ge n_0$.

1. Đặt $c = \frac1a$ và $R = T(c)$. Chỉ ra rằng $R$ khả nghịch, và rằng $T(a) = B + K$ với $B = R^{-1}$ và một toán tử compact $K$.
2. Chỉ ra rằng $Q_n R Q_n = T(z)^n \, R \, T(z^{-1})^n$. Kết luận rằng toán tử này khả nghịch trên ảnh của $Q_n$, với một nghịch đảo có chuẩn không vượt quá $\lVert B \rVert$.
3. Cho $y$ thuộc ảnh của $P_n$. Tìm $w$ thuộc ảnh của $Q_n$ sao cho $x = R(y + w)$ thuộc ảnh của $P_n$. Kết luận rằng $P_n B P_n$ khả nghịch trên ảnh của $P_n$ với *mỗi* $n$, và rằng nghịch đảo $D_n$ của nó thỏa mãn $\lVert D_n \rVert \le \lVert R \rVert + \lVert R \rVert^2 \lVert B \rVert$.
4. Chỉ ra rằng $D_n P_n f \to R f$ với mỗi $f \in H^2$, và rằng $\lVert (D_n P_n - R) K \rVert \to 0$.
5. Chứng minh khẳng định về $T_n(a)$.
6. Chỉ ra rằng $T_n(a)^{-1} P_n g \to T(a)^{-1} g$ với mỗi $g \in H^2$.
:::

::: exercise exr:gkrn-counts {level=2 compute=true}
Chọn một đa thức Laurent $a$ mà đường cong của nó có một miền với số vòng quấn dương và một miền với số vòng quấn âm. Một ví dụ là $a(z) = z^2 + \frac{3}{2z}$.

1. Vẽ đường cong, hoặc in nó ra bằng hàm `Picture` của `examples/N24/index`. Chọn một $\lambda$ trong mỗi miền mà bạn thấy. Với mỗi $\lambda$, tính số vòng quấn của $a - \lambda$ và số vectơ độc lập trong hạt nhân của $T(a) - \lambda$ và của toán tử liên hợp, như trong @ex:gkrn-opening.
2. Kiểm tra các số này bằng các không điểm của $a - \lambda$ trong đĩa đơn vị và lũy thừa của $z$ ở mẫu số.
3. Câu trả lời của bạn có thay đổi không nếu bạn lấy số cột gấp đôi? Giải thích sự thay đổi, nếu có, bằng các không điểm của $a - \lambda$.
4. Lấy một $\lambda$ trên đường cong. Số mà `Nullity` trả về phụ thuộc thế nào vào số cột $n$ và vào ngưỡng sai số $\varepsilon$?
:::

::: exercise exr:gkrn-lean-shift {level=2 lean=true}
Trên không gian $\ell^2(\mathbb{N})$, gọi $V$ là toán tử dịch phải và $W$ là toán tử dịch trái. Chứng minh trong Lean rằng $W V = I$ và $I - V W$ có hạng 1. Kết luận rằng $V$ là một toán tử Fredholm có chỉ số $-1$. Dùng `ContinuousLinearMap.isFredholm_iff_exists_isQuasiInverse`.
:::

## Cùng trao đổi

1. Chỉ số của $T(a)$ không thay đổi nếu ta thay đổi $a$ một ít hoặc cộng thêm một toán tử compact. Số chiều của hạt nhân có thể thay đổi. Với một phương trình từ một ứng dụng, bạn muốn biết số nào trong hai số này, và bạn có thể tính số nào bằng các số đã làm tròn?
2. Ba chứng minh trong chương này tìm một chỉ số: bằng một đường đến một toán tử đơn giản, bằng một vết, và bằng cách đếm các vectơ của hạt nhân với một chương trình. Mỗi cách cần biết gì về ký hiệu, và mỗi cách cho gì ngoài chỉ số?
3. Một đồng nghiệp tính các trị riêng của các ma trận $T_n(a)$ với $n = 100, 200, 400$. Chúng nằm trên một đoạn thẳng, và đoạn thẳng này không thay đổi nữa. Người đồng nghiệp nói: “Vậy phổ của toán tử là đoạn thẳng này.” Bạn trả lời thế nào, và bạn đề nghị phép tính thứ hai nào?
