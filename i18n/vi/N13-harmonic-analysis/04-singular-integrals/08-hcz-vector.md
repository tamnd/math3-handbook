---
title: "Giá trị trong một không gian Hilbert"
source: content/N13-harmonic-analysis/04-singular-integrals/08-hcz-vector.md
source_hash: "ca996d9d"
translator: agent
reviewed_by: ""
---

Chương 5 cắt một hàm thành vô hạn mảnh và cần một cận cho tất cả chúng cùng một lúc. Để làm điều này ta cho các hàm nhận giá trị trong một không gian Hilbert. Mọi chuẩn ở đây trước hết được lấy trên các giá trị. Với một không gian Hilbert phức hữu hạn chiều $\mathcal{H}$, $L^p(\mathbb{R}^n; \mathcal{H})$ là không gian các hàm đo được $f : \mathbb{R}^n \to \mathcal{H}$ mà $|f(x)|$ thuộc $L^p$, với chuẩn này. Với một ánh xạ tuyến tính $B$ giữa hai không gian như vậy, $|B|$ là chuẩn toán tử. Các giá trị $K(x, y)$ của một nhân bây giờ là các ánh xạ tuyến tính từ $\mathcal{H}_1$ vào $\mathcal{H}_2$, còn @eq:hcz-off-diagonal và mọi điều kiện vẫn có dạng như cũ.

::: theorem thm:hcz-vector (Giá trị trong một không gian Hilbert) {lean="none: new; Mathlib has no singular integrals"}
Cho $\mathcal{H}_1$ và $\mathcal{H}_2$ là các không gian Hilbert phức có số chiều hữu hạn. Các hằng số $C_n$ dưới đây chỉ phụ thuộc vào $n$, và không phụ thuộc vào hai số chiều đó.

1. Cho $T$ tuyến tính từ $L^2(\mathbb{R}^n; \mathcal{H}_1)$ vào $L^2(\mathbb{R}^n; \mathcal{H}_2)$ với $\lVert Tf \rVert_2 \le A \lVert f \rVert_2$, và có một nhân $K$ ngoài đường chéo sao cho $K(x, y)$ và $K(y, x)$ thỏa mãn điều kiện Hörmander với hằng số $A$. Khi đó với $1 < p < \infty$ và $\alpha > 0$
$$ \lVert Tf \rVert_p \le C_n A \max(p, p') \lVert f \rVert_p \quad (f \in L^2 \cap L^p) , \qquad |\{|Tf| > \alpha\}| \le \frac{C_n A}{\alpha} \lVert f \rVert_1 \quad (f \in L^1 \cap L^2) . $$ {#eq:hcz-vector}
2. Cho $K$ ánh xạ $\mathbb{R}^n \setminus \{0\}$ vào các ánh xạ tuyến tính từ $\mathcal{H}_1$ vào $\mathcal{H}_2$, và cho nó thỏa mãn @eq:hcz-size, @eq:hcz-smooth và @eq:hcz-cancel. Khi đó mọi tích phân bị cắt $T_{\varepsilon,R}$ thỏa mãn @eq:hcz-vector.
:::

Nếu ta áp dụng @thm:hcz-weak cho từng phần tử của ma trận $K$, các hằng số tăng theo số chiều. Vậy ta đi lại chứng minh một lần nữa và kiểm tra rằng nó chỉ dùng chuẩn của các giá trị.

::: proof
*Cận yếu.* Ta có thể lấy $A = 1$. Trong @thm:hcz-decomposition cho $Q_k$ là các hình lập phương dừng của $|f|$, và cho $m_k$ là trung bình của $f$ trên $Q_k$. Vì $|m_k|$ không quá trung bình của $|f|$, cả bốn phần đều đúng với cùng chứng minh đó. Trong phần 1 của @thm:hcz-weak ta đã dùng cận trên $L^2$, bất đẳng thức $|K(x, y) v - K(x, z) v| \le |K(x, y) - K(x, z)| \, |v|$ và bất đẳng thức tam giác. Vậy @eq:hcz-weak đúng với cùng $C_n$. Chứng minh của @lem:hcz-extension cũng đúng, và $T$ được xác định trên $L^1 + L^2$.

*Nội suy.* Cố định $f$ trong $L^2 \cap L^p$, $1 < p \le \frac32$, và cho $e(x) = f(x) / |f(x)|$, hoặc $0$ tại những điểm mà $f(x) = 0$. Với các hàm vô hướng $\varphi \in L^1 + L^2$ cho $S\varphi = |T(\varphi e)|$. Khi đó $S$ dưới tuyến tính. Vì $|\varphi e| \le |\varphi|$, nó có kiểu yếu $(1, 1)$ với hằng số $C_n$ và có kiểu $(2, 2)$ với hằng số $1$. Vậy @thm:hip-marcinkiewicz cho $\lVert S\varphi \rVert_p \le 6 C_n p' \lVert \varphi \rVert_p$ như trong @eq:hcz-constant. Với $\varphi = |f|$ ta có $S\varphi = |Tf|$.

*Đối ngẫu.* Toán tử liên hợp $T^{\mathsf a}$ của $T$ trên $L^2$ có nhân $K(y, x)^{\mathsf a}$ ngoài đường chéo, theo lập luận trong phần 3 của @thm:hcz-weak. Chuẩn của một ánh xạ tuyến tính bằng chuẩn của ánh xạ liên hợp của nó, nên các bước trên đúng với $T^{\mathsf a}$. Cho $p \ge 3$, và cho $\varphi \ge 0$ là một hàm đơn giản bằng $0$ ở ngoài một tập có độ đo hữu hạn. Với $e = Tf / |Tf|$, hoặc $0$ tại những điểm mà $Tf = 0$,
$$ \int |Tf| \, \varphi \, dx = \int \langle Tf, \varphi e \rangle \, dx = \int \langle f, T^{\mathsf a}(\varphi e) \rangle \, dx \le 6 C_n \, p \, \lVert f \rVert_p \lVert \varphi \rVert_{p'} . $$
Với một hàm đơn giản phức $h$ ta dùng $\varphi = |h|$. Vậy @lem:hip-converse cho cận của $|Tf|$. Với $\frac32 < p < 3$ ta nội suy giữa $\frac43$ và $4$, lại với $S$.

*Phần 2.* Chứng minh của @lem:hcz-truncated và cận @eq:hcz-l2 chỉ dùng bất đẳng thức tam giác, nên chúng đúng với chuẩn toán tử. Trong các cơ sở trực chuẩn, định lý Plancherel đúng với từng thành phần, và tổng theo các thành phần cho $\lVert T_{\varepsilon,R} f \rVert_2 \le C_n A \lVert f \rVert_2$. Nhân bị cắt và phản xạ của nó thỏa mãn điều kiện Hörmander với hằng số $C_n A$. Bây giờ dùng phần 1.
:::

::: example ex:hcz-many-functions (Nhiều hàm cùng một lúc)
Cho $T$ là một toán tử như trong @thm:hcz-weak, với cả hai điều kiện Hörmander. Cho $\mathcal{H}_1 = \mathcal{H}_2 = \mathbb{C}^N$, và cho $T$ tác động lên từng thành phần của $(f_1, \dots, f_N)$. Nhân là $K(x, y)$ nhân với ma trận đơn vị, có chuẩn $|K(x, y)|$, và chuẩn trên $L^2$ bằng chuẩn với một thành phần. Vậy
$$ \Big\lVert \Big( \sum_{j=1}^N |T f_j|^2 \Big)^{1/2} \Big\rVert_p \le C_n A \max(p, p') \, \Big\lVert \Big( \sum_{j=1}^N |f_j|^2 \Big)^{1/2} \Big\rVert_p $$ {#eq:hcz-sequence}
với mọi $N$, với cùng một hằng số. Theo hội tụ đơn điệu điều này cũng đúng với các dãy vô hạn.
:::

## Hai đầu mút

Tại $p = 1$ và $p = \infty$ các cận trên $L^p$ không đúng. Biến đổi Hilbert của $1_{[0,1]}$ là $\frac1\pi \log \big| \frac{x}{x - 1} \big|$ (@exr:plch-hilbert-interval). Nó không khả tích ở $\infty$, và không bị chặn gần $0$ và $1$. Các cận cũng không đúng với câu hỏi đầu tiên của ta.

::: example ex:hcz-endpoints (Không có cận với $p = 1$ và $p = \infty$)
Trong mặt phẳng cho $\chi$ là một hàm trơn có giá compact và $\chi = 1$ trên hình tròn đơn vị. Với $0 < \varepsilon < 1$ cho
$$ u_\varepsilon(x) = \chi(x) \log (\varepsilon^2 + |x|^2) , \qquad v_\varepsilon(x) = x_1 x_2 \, u_\varepsilon(x) . $$
Ở ngoài hình tròn đơn vị, $u_\varepsilon$ và các đạo hàm của nó có các cận không phụ thuộc vào $\varepsilon$. Trên hình tròn $\Delta u_\varepsilon = \frac{4 \varepsilon^2}{(|x|^2 + \varepsilon^2)^2}$, với tích phân không quá $4\pi$, và $\partial_1 \partial_2 u_\varepsilon = -\frac{4 x_1 x_2}{(|x|^2 + \varepsilon^2)^2}$. Tích phân của giá trị tuyệt đối của nó là $8 \int_0^1 \frac{r^3}{(r^2 + \varepsilon^2)^2} dr \ge 8 \log \frac1\varepsilon - C$. Vậy @eq:hcz-question không đúng với $p = 1$. Ta cũng có
$$ \Delta v_\varepsilon = \frac{8 x_1 x_2}{|x|^2 + \varepsilon^2} + \frac{4 \varepsilon^2 x_1 x_2}{(|x|^2 + \varepsilon^2)^2} , \qquad \partial_1 \partial_2 v_\varepsilon(0) = 2 \log \varepsilon . $$ {#eq:hcz-endpoint}
Trên hình tròn $|\Delta v_\varepsilon| \le \frac92$, vì $2 |x_1 x_2| \le |x|^2$. Vậy @eq:hcz-question cũng không đúng với $p = \infty$.
:::

Trong @fig:hcz-type ta gom lại những gì còn đúng. Tại $p = 1$ cận yếu vẫn còn. Để có một cận mạnh ta phải làm cho không gian ở đầu mút nhỏ đi hoặc lớn lên. Chương 7 chứng minh rằng $T$ ánh xạ $L^\infty$ vào không gian $\mathrm{BMO}$ các hàm có dao độ trung bình bị chặn. Chương 8 chứng minh rằng nó ánh xạ không gian Hardy $H^1$, một không gian con của $L^1$, vào $L^1$.

::: figure fig:hcz-type {fig=n13-hcz-type width=0.72}
Biểu đồ kiểu của một toán tử Calderón-Zygmund trên đường chéo $q = p$. Tại $\frac1p = \frac12$ (điểm đen) cận là một giả thiết, và với $0 < \frac1p < 1$ (nét đậm) nó là một định lý. Tại các điểm rỗng nó không đúng với biến đổi Hilbert, và các nhãn cho biết điều gì đúng ở đó.
:::

Với một tích chập, @eq:hcz-cancel cho cận trên $L^2$. Với các nhân khác có một tiêu chuẩn.

::: remark rem:hcz-t1 (Định lý T1)
Cho $T$ là một ánh xạ tuyến tính liên tục từ $\mathcal{S}(\mathbb{R}^n)$ vào $\mathcal{S}'(\mathbb{R}^n)$. Cho $K$ là một nhân Calderón-Zygmund với $\langle T\varphi, \psi \rangle = \iint K(x, y) \varphi(y) \psi(x) \, dy \, dx$ với mọi $\varphi$, $\psi \in C_c^\infty(\mathbb{R}^n)$ có giá rời nhau. **Định lý T1** nói rằng $T$ thác triển được thành một toán tử bị chặn trên $L^2(\mathbb{R}^n)$ khi và chỉ khi ba điều sau đúng [@davidjourne1984]. Các hàm $T1$ và $T'1$, mà ta phải định nghĩa một cách cẩn thận, thuộc $\mathrm{BMO}$. Ngoài ra $|\langle T\varphi, \psi \rangle| \le C r^n$ với mọi $\varphi$ và $\psi$ là các bướu trơn có độ cao $1$ trên cùng một hình cầu bán kính $r$, với cùng một $C$ cho mọi hình cầu. Vậy chỉ cần thử $T$ trên hàm $1$ và trên các bướu. Ta không dùng định lý này.
:::

::: check chk:hcz-vector
1. Cho $\mathcal{H}_1 = \mathbb{C}$ và $\mathcal{H}_2 = \mathbb{C}^n$, và cho $T f = (R_1 f, \dots, R_n f)$. Chuẩn của $T$ trên $L^2$ bằng bao nhiêu? Từ @thm:hcz-vector ta được cận nào?
2. Bất đẳng thức tam giác sẽ cho hằng số nào trong @eq:hcz-sequence với $N$ hàm?
3. Kiểm tra $\partial_1 \partial_2 v_\varepsilon(0) = 2 \log \varepsilon$.
:::
