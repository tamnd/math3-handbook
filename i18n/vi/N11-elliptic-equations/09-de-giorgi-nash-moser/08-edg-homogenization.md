---
title: "Hỗn hợp ở quy mô nhỏ"
source: content/N11-elliptic-equations/09-de-giorgi-nash-moser/08-edg-homogenization.md
source_hash: "331c6e50"
translator: agent
reviewed_by: ""
---

## Một vật liệu có cấu trúc ẩn

Bê tông, xương và sợi cacbon là các hỗn hợp. Nhìn từ xa, chúng trông đồng đều, và một kỹ sư muốn có một con số cho độ dẫn nhiệt. @prop:ewk-harmonic-mean cho con số này với các lớp mỏng: theo hướng vuông góc với các lớp, nó là trung bình điều hòa. Trong mặt phẳng và trong không gian thì nó là gì?

Cho $A$ có chu kỳ $1$ theo mỗi biến, và đặt $Y = (0, 1)^n$. Với $\varepsilon > 0$, ta xét phương trình
$$ -\operatorname{div} \big( A(\tfrac x\varepsilon) \nabla u_\varepsilon \big) = f \quad \text{trong } U , \qquad u_\varepsilon \in H_0^1(U) . $$ {#eq:edg-periodic}
**Thuần nhất hóa tuần hoàn** là việc nghiên cứu giới hạn $\varepsilon \to 0$ của một phương trình như vậy. Gọi $H_{\mathrm{per}}^1$ là không gian các hàm trên $\mathbb{R}^n$ có chu kỳ $1$ theo mỗi biến và thuộc $H^1$ của mỗi hình cầu.

Ta xét một mẩu vật liệu lớn so với cấu trúc và nhỏ so với $U$. Ở đó $\nabla u_\varepsilon$ có một giá trị trung bình $e$. Trong ô, nghiệm là $e \cdot y$ cộng với một phần hiệu chỉnh tuần hoàn. Vậy với $e \in \mathbb{R}^n$, gọi $\chi_e \in H_{\mathrm{per}}^1$ là hàm có trung bình $0$ trên $Y$ và
$$ \int_Y A (e + \nabla \chi_e) \cdot \nabla \varphi \, dy = 0 \qquad \text{với mọi } \varphi \in H_{\mathrm{per}}^1 . $$ {#eq:edg-cell}
Hàm này tồn tại và duy nhất theo @thm:hilb-lax-milgram, vì @thm:esm-poincare-wirtinger chặn chuẩn bằng $\lVert \nabla \chi \rVert$ trên các hàm có trung bình $0$. Thông lượng trung bình
$$ \bar A e = \int_Y A (e + \nabla \chi_e) \, dy $$ {#eq:edg-homogenized}
tuyến tính theo $e$. Ma trận $\bar A$ là **hệ số thuần nhất hóa** của $A$. Nó là hằng.

::: proposition prop:edg-homogenization (Thuần nhất hóa)
Cho $U$ bị chặn, $f \in L^2(U)$, và cho $A$ thỏa mãn @eq:ewk-elliptic và có chu kỳ $1$ theo mỗi biến. Khi $\varepsilon \to 0$, các nghiệm $u_\varepsilon$ của @eq:edg-periodic hội tụ trong $L^2(U)$ và hội tụ yếu trong $H_0^1(U)$ tới nghiệm $u \in H_0^1(U)$ của
$$ -\operatorname{div}(\bar A \nabla u) = f \quad \text{trong } U . $$ {#eq:edg-limit}
Các thông lượng $A(\frac x\varepsilon) \nabla u_\varepsilon$ hội tụ yếu trong $L^2(U)$ tới $\bar A \nabla u$.
:::

::: proof
*Kế hoạch.* Không thể nhân hai dãy chỉ hội tụ yếu rồi lấy giới hạn. Tích của $A(\frac x\varepsilon)$ và $\nabla u_\varepsilon$ thuộc loại này. Ta dùng các hàm thử cũng dao động, được dựng từ chính $A$. Khi đó các tích xấu triệt tiêu nhau. Đây là ý tưởng của Tartar.

*Các trung bình.* Nếu $\psi \in L^2(Y)$ được thác triển với chu kỳ $1$, thì $\psi(\frac x\varepsilon) \rightharpoonup \int_Y \psi \, dy$ yếu trong $L^2(U)$. Các chuẩn bị chặn, và với hàm chỉ thị của một hình lập phương, hai vế bằng nhau, sai khác phần của các ô chạm vào biên của hình lập phương.

*Ma trận $\bar A$.* Lấy $\varphi = \chi_e$ trong @eq:edg-cell, ta được
$$ \bar A e \cdot e = \int_Y A (e + \nabla \chi_e) \cdot (e + \nabla \chi_e) \, dy \ge a_0 \int_Y |e + \nabla \chi_e|^2 \, dy \ge a_0 |e|^2 , $$
vì $\nabla \chi_e$ có trung bình $0$. Gọi $\chi_e'$ là các hàm ứng với ma trận chuyển vị $A^{\mathsf T}$. Theo @eq:edg-cell cho $A$ và cho $A^{\mathsf T}$
$$ \int_Y A^{\mathsf T} (e' + \nabla \chi_{e'}') \, dy \cdot e = \int_Y A (e + \nabla \chi_e) \cdot (e' + \nabla \chi_{e'}') \, dy = \bar A e \cdot e' . $$
Vậy hệ số thuần nhất hóa của $A^{\mathsf T}$ là $\bar A^{\mathsf T}$.

*Các giới hạn yếu.* Hàm thử $u_\varepsilon$ cho thấy $u_\varepsilon$ bị chặn trong $H_0^1(U)$. Vậy các thông lượng $\sigma_\varepsilon = A(\frac x\varepsilon) \nabla u_\varepsilon$ bị chặn trong $L^2(U)$. Theo @thm:wtop-reflexive-ball và @thm:esm-rellich-kondrachov, có một dãy $\varepsilon \to 0$ với $u_\varepsilon \rightharpoonup u$ yếu trong $H_0^1(U)$, $u_\varepsilon \to u$ trong $L^2(U)$ và $\sigma_\varepsilon \rightharpoonup \sigma$ yếu trong $L^2(U)$. Giới hạn thỏa mãn $\int_U \sigma \cdot \nabla v \, dx = \int_U f v \, dx$ với mọi $v \in H_0^1(U)$. Ta phải chứng tỏ $\sigma = \bar A \nabla u$.

*Các hàm thử dao động.* Cho $e \in \mathbb{R}^n$ và đặt $w_\varepsilon(x) = e \cdot x + \varepsilon \chi_e'(\frac x\varepsilon)$. Khi đó $w_\varepsilon \to e \cdot x$ trong $L^2(U)$. Trường $\tau_\varepsilon = A^{\mathsf T}(\frac x\varepsilon) \nabla w_\varepsilon$ thỏa mãn $\int \tau_\varepsilon \cdot \nabla v \, dx = 0$ với mọi $v \in H_0^1(U)$ có giá compact. Để thấy điều này, dùng @eq:edg-cell cho $A^{\mathsf T}$, trong đó $\varphi$ là tổng các bản tịnh tiến của $v(\varepsilon y)$ theo các vectơ nguyên. Hơn nữa $\tau_\varepsilon \rightharpoonup \bar A^{\mathsf T} e$ yếu. Cho $\varphi \in C_c^\infty(U)$. Ta thay $\varphi w_\varepsilon$ vào phương trình của $u_\varepsilon$ và $\varphi u_\varepsilon$ vào phương trình của $w_\varepsilon$:
$$ \int_U \varphi \, \sigma_\varepsilon \cdot \nabla w_\varepsilon + \int_U w_\varepsilon \, \sigma_\varepsilon \cdot \nabla \varphi = \int_U f \varphi w_\varepsilon , \qquad \int_U \varphi \, \tau_\varepsilon \cdot \nabla u_\varepsilon + \int_U u_\varepsilon \, \tau_\varepsilon \cdot \nabla \varphi = 0 . $$ {#eq:edg-tartar}
Tích phân đầu tiên của phương trình thứ nhất và tích phân đầu tiên của phương trình thứ hai bằng nhau: cả hai đều là $\int \varphi \, A(\frac x\varepsilon) \nabla u_\varepsilon \cdot \nabla w_\varepsilon$. Khi ta trừ hai phương trình, hai tích phân này triệt tiêu. Trong mọi tích phân khác, một thừa số hội tụ yếu và thừa số kia hội tụ theo chuẩn. Ở giới hạn
$$ \int_U (e \cdot x) \, \sigma \cdot \nabla \varphi \, dx - \int_U u \, \bar A^{\mathsf T} e \cdot \nabla \varphi \, dx = \int_U f \varphi \, (e \cdot x) \, dx = \int_U \sigma \cdot \nabla \big( \varphi \, (e \cdot x) \big) \, dx . $$
Vậy $\int \varphi \, \sigma \cdot e \, dx = - \int u \, \bar A^{\mathsf T} e \cdot \nabla \varphi \, dx = \int \varphi \, \bar A \nabla u \cdot e \, dx$. Điều này đúng với mọi $\varphi$ và $e$, và do đó $\sigma = \bar A \nabla u$. Nghiệm của @eq:edg-limit là duy nhất. Vậy mỗi dãy $\varepsilon \to 0$ có một dãy con với cùng các giới hạn đó, và cả họ hội tụ.
:::

Giới hạn yếu của $A(\frac x\varepsilon)$ là trung bình cộng, và nói chung nó không phải là $\bar A$. Đây là chỗ mục này gắn với định lý chính của chương. Các ma trận $A(\frac x\varepsilon)$ đều có cùng các hằng số $a_0$ và $a_1$. Cho $f \in L^2(U) \cap L^{q/2}(U)$ với $q > n$, và cho $U$ có phần bù dày. Theo @thm:edg-boundary, các hàm $u_\varepsilon$ bị chặn trong $C^{0,\gamma}(\bar U)$, với cùng một $\gamma$ cho mọi $\varepsilon$. Theo @thm:asc-arzela-ascoli, chúng hội tụ *đều* tới $u$ (@fig:edg-homogenization). Một ước lượng dùng độ trơn của $A$ không thể chứng tỏ điều này, vì các đạo hàm của $A(\frac x\varepsilon)$ tăng như $\frac1\varepsilon$.

::: figure fig:edg-homogenization {fig=n11-edg-homogenization width=0.95}
Các nghiệm của @eq:edg-periodic trong hình vuông đơn vị với $f = 1$, trên đường thẳng $x_2 = 0.45$. Vật liệu là một bàn cờ với các độ dẫn nhiệt $1$ và $9$. Đường cong đậm là giới hạn ứng với $\bar A = 3$. (a) $\varepsilon = \frac14$. (b) $\varepsilon = \frac1{16}$.
:::

## Các cận và một giá trị chính xác

Cho $A = k(y) I$ với một hàm vô hướng $k$. Theo @eq:edg-cell, số $\bar A e \cdot e$ là giá trị nhỏ nhất của $\int_Y k \, |e + \nabla \varphi|^2 \, dy$ trên mọi $\varphi \in H_{\mathrm{per}}^1$. Cách chọn $\varphi = 0$ cho một cận trên. Bất đẳng thức Cauchy-Schwarz cho $|e|^2 = \big| \int_Y (e + \nabla \varphi) \, dy \big|^2 \le \int_Y \frac{dy}{k} \int_Y k \, |e + \nabla \varphi|^2 \, dy$. Vậy
$$ \Big( \int_Y \frac{dy}{k} \Big)^{-1} |e|^2 \le \bar A e \cdot e \le \int_Y k \, dy \; |e|^2 . $$ {#eq:edg-means}
Với các lớp, cả hai đầu đều đạt được, theo hướng vuông góc với các lớp và dọc theo các lớp (@ex:ewk-means).

::: proposition prop:edg-checkerboard (Bàn cờ)
Chia mặt phẳng thành các hình vuông cạnh $\frac12$, tô màu như một bàn cờ, và cho $A = a I$ trên các ô trắng và $A = b I$ trên các ô đen, với $a, b > 0$. Khi đó $\bar A = \sqrt{ab} \, I$.
:::

@exr:edg-turn yêu cầu bạn chứng minh. Một phép quay $90$ độ biến một gradient thành một trường có divergence $0$. Vì thế nó biến bài toán ứng với $A$ thành bài toán ứng với $A^{-1}$, và nếu không kể thừa số $ab$, đó vẫn là bàn cờ ban đầu với hai màu đổi chỗ.

::: example ex:edg-checkerboard (Các độ dẫn nhiệt 1 và 4)
Bàn cờ của $1$ và $4$ dẫn nhiệt như một tấm đồng đều có độ dẫn nhiệt $2$. Trung bình điều hòa là $1.6$ và trung bình cộng là $2.5$, và $2$ nằm giữa chúng. Tỉ lệ của các vật liệu không quyết định tất cả. Các lớp của chính hai vật liệu này, mỗi thứ một nửa, có $1.6$ theo một hướng và $2.5$ theo hướng kia.
:::

Các hạt trong @fig:edg-opening không tuần hoàn. Mỗi hạt nhận vật liệu của nó bằng cách tung một đồng xu. Với các cấu trúc ngẫu nhiên có cùng phân phối xác suất ở mọi nơi, và có các phần xa nhau gần như độc lập, cũng có một ma trận hằng $\bar A$. Ô được thay bằng một hộp lớn. Trung bình trên hộp là ngẫu nhiên, và câu hỏi là nó ổn định nhanh tới mức nào. Cuốn sách của Armstrong, Kuusi và Mourrat [@armstrong2019] cho các câu trả lời chính xác. Ý tưởng xuất phát của họ gần với chương này: ở quy mô lớn, các nghiệm có dáng điệu như nghiệm của phương trình với hệ số hằng. Vì thế ở quy mô lớn chúng chính quy *hơn* ở quy mô nhỏ. @exr:edg-random đo độ phân tán cho các hộp có cạnh $16$, $32$ và $64$.

::: check chk:edg-homogenization
1. Hãy tính $\chi_e$ và $\bar A$ từ @eq:edg-cell khi $n = 1$.
2. Trong mỗi phương trình của @eq:edg-tartar, hai dãy nào chỉ hội tụ yếu, và vì sao tích của chúng không xuất hiện ở giới hạn?
3. Một bàn cờ có các độ dẫn nhiệt $1$ và $100$. Hãy so sánh $\bar A$ với các cận trong @eq:edg-means.
4. Sự hội tụ $\nabla u_\varepsilon \to \nabla u$ có đúng theo chuẩn của $L^2(U)$ không?
:::
