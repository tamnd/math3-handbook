---
title: Ánh xạ tuyến tính
source: content/N10-dynamical-systems/02-hartman-grobman/01-hgr-linear-maps.md
source_hash: "83d244c0"
translator: agent
reviewed_by: ""
---

Một ánh xạ tuyến tính $x \mapsto Ax$ của $\mathbb{R}^n$ là ánh xạ đơn giản nhất có một điểm bất động, và các quỹ đạo $A^k x$ của nó có thể tính được. Mục này phân loại các ánh xạ tuyến tính theo môđun của các trị riêng của chúng, như N4 đã phân loại các dòng tuyến tính theo phần thực. Các quỹ đạo của một dòng $e^{tA}$ tăng hay giảm như $e^{t \operatorname{Re} \lambda}$. Các quỹ đạo của một ánh xạ tăng hay giảm như $|\lambda|^k$, nên đường tròn đơn vị thay chỗ cho trục ảo.

## Co, giãn và hyperbolic

::: definition def:hgr-hyperbolic-linear (Ánh xạ tuyến tính hyperbolic)
Cho $A$ là một ma trận thực khả nghịch cỡ $n \times n$. Ánh xạ tuyến tính $x \mapsto Ax$ là *co* nếu mọi trị riêng của $A$ có môđun nhỏ hơn $1$, và là *giãn* nếu mọi trị riêng có môđun lớn hơn $1$. Nó là một **ánh xạ tuyến tính hyperbolic** nếu không trị riêng nào của $A$ có môđun $1$.
:::

Các trị riêng ở đây là các trị riêng phức, nên một phép quay mặt phẳng một góc $\theta$, với các trị riêng $e^{\pm i\theta}$, không là hyperbolic, dù nó không có trị riêng thực nào. Một ánh xạ co hay giãn thì là hyperbolic.

Cho $A$ là hyperbolic. **Không gian con ổn định** $E^s$ của $A$ là tổng của các không gian riêng suy rộng (@def:jor-generalized-eigenspace) của các trị riêng có môđun nhỏ hơn $1$. **Không gian con không ổn định** $E^u$ là tổng của các không gian riêng suy rộng của các trị riêng có môđun lớn hơn $1$. Với một cặp trị riêng phức, ta lấy phần thực và phần ảo của các vectơ riêng suy rộng, như trong N4, nên cả hai đều là các không gian con thực.

::: proposition prop:hgr-splitting (Phân tách)
Cho $A$ là hyperbolic. Khi đó $\mathbb{R}^n = E^s \oplus E^u$, cả hai không gian con đều bất biến dưới $A$, và

1. $A^k x \to 0$ khi $k \to \infty$ khi và chỉ khi $x \in E^s$;
2. $A^{-k} x \to 0$ khi $k \to \infty$ khi và chỉ khi $x \in E^u$;
3. nếu $x \notin E^s \cup E^u$ thì $|A^k x| \to \infty$ cả khi $k \to \infty$ lẫn khi $k \to -\infty$.
:::

::: proof
Tổng và tính bất biến đến từ @thm:jor-decomposition, vì mọi trị riêng nằm trong một trong hai nhóm. Trên $E^s$, hạn chế $A_s$ của $A$ có bán kính phổ $\rho_s < 1$. Theo công thức Gelfand (@thm:man-gelfand), $\lVert A_s^k \rVert^{1/k} \to \rho_s$, nên $\lVert A_s^k \rVert \le c^k$ với một $c < 1$ nào đó và mọi $k$ đủ lớn, và $A^k x \to 0$ với $x \in E^s$. Tương tự, $A^{-1}$ có bán kính phổ nhỏ hơn $1$ trên $E^u$, và $A^{-k} x \to 0$ với $x \in E^u$. Viết $x = x_s + x_u$. Nếu $x_u \ne 0$ thì $x_u = A^{-k}(A^k x_u)$ với $|A^{-k}(A^k x_u)| \le c^k |A^k x_u|$ khi $k$ lớn và một $c < 1$ nào đó, nên $|A^k x_u| \to \infty$, trong khi $A^k x_s \to 0$. Vậy $A^k x \to 0$ chỉ khi $x_u = 0$, và điều này chứng minh 1; còn 2 là cùng phát biểu đó cho $A^{-1}$. Nếu $x$ không nằm trong không gian con nào, cả $x_s$ lẫn $x_u$ đều khác không, và lập luận trên cho 3.
:::

## Một chuẩn thích nghi

Chuẩn Euclid có thể che giấu một phép co. Ma trận với các hàng $(0.5, 1)$ và $(0, 0.5)$ là co, nhưng nó gửi $(0, 1)$ tới $(1, 0.5)$, một vectơ dài hơn. Các lũy thừa của nó chỉ làm co mọi vectơ sau một vài bước. Một chuẩn khác làm cho phép co hiện ra ngay từ bước đầu tiên.

::: theorem thm:hgr-adapted-norm (Chuẩn thích nghi)
Cho $A$ là hyperbolic, cho $\rho_s < 1$ là bán kính phổ của $A$ trên $E^s$, và cho $\rho_u < 1$ là bán kính phổ của $A^{-1}$ trên $E^u$. Với mọi $\lambda$ thỏa $\max(\rho_s, \rho_u) < \lambda < 1$, có các chuẩn trên $E^s$ và $E^u$ sao cho
$$ \lVert A x \rVert \le \lambda \lVert x \rVert \ (x \in E^s), \qquad \lVert A^{-1} x \rVert \le \lambda \lVert x \rVert \ (x \in E^u) . $$ {#eq:hgr-adapted}
Với $\lVert x \rVert = \max(\lVert x_s \rVert, \lVert x_u \rVert)$ cho $x = x_s + x_u$, đây là một chuẩn trên $\mathbb{R}^n$.
:::

::: proof
Chọn một cơ sở của $E^s$ và xem $A_s$ như một ma trận thực cỡ $k \times k$. Theo @lem:man-norm-near-rho, áp dụng với $\varepsilon = \lambda - \rho_s$, có một chuẩn trên $\mathbb{C}^k$ mà chuẩn toán tử của nó cho $\lVert A_s \rVert \le \lambda$. Hạn chế của nó lên $\mathbb{R}^k$ là một chuẩn, và $\lVert A_s x \rVert \le \lambda \lVert x \rVert$ cũng đúng với $x$ thực. Cùng lập luận đó với $A^{-1}$ trên $E^u$ cho bất đẳng thức thứ hai. Giá trị lớn nhất của hai chuẩn trên hai phần của một tổng trực tiếp là một chuẩn.
:::

Một chuẩn thỏa @eq:hgr-adapted là một *chuẩn thích nghi* cho $A$. Với chuẩn này, các phép chiếu $x \mapsto x_s$ và $x \mapsto x_u$ có chuẩn không quá $1$. Mọi chuẩn trên $\mathbb{R}^n$ đều tương đương, nên một phát biểu về sự hội tụ hay tính bị chặn không phụ thuộc vào chuẩn, còn một phát biểu về một bước thì có phụ thuộc. @fig:hgr-adapted-norm cho thấy các quả cầu đơn vị của hai chuẩn cho một ma trận có một khối Jordan. N4 đã dựng một tích trong thích nghi cho dòng trong @lem:lzn-adapted; ở đây một chuẩn là đủ, và giá trị lớn nhất của hai phần dễ dùng hơn một tích trong.

::: figure fig:hgr-adapted-norm {fig=n10-hgr-adapted-norm panels=2 width=1.0}
Ma trận co với các hàng $(0.5, 1)$ và $(0, 0.5)$. (a) Hình tròn đơn vị Euclid và ảnh của nó, một elip nhô ra ngoài hình tròn. (b) Quả cầu đơn vị của chuẩn $\max(|x|/4, |y|)$, hình chữ nhật $|x| \le 4$, $|y| \le 1$, và ảnh của nó, một hình bình hành nằm bên trong hình chữ nhật đã co lại theo hệ số $\lambda = 0.75$ (nét đứt).
:::

## Ánh xạ tuyến tính phẳng

Trong mặt phẳng, các trị riêng quyết định bức tranh. Cho $A$ có các trị riêng thực $\lambda_1$ và $\lambda_2$ với các vectơ riêng $v_1$ và $v_2$. Trong tọa độ $x = a v_1 + b v_2$, ánh xạ là $(a, b) \mapsto (\lambda_1 a, \lambda_2 b)$. Các quỹ đạo của nó nằm trên các đường cong
$$ |b| = C \, |a|^{\gamma}, \qquad \gamma = \frac{\log |\lambda_2|}{\log |\lambda_1|} , $$ {#eq:hgr-invariant-curves}
vì $|\lambda_2 b| = |\lambda_1|^{\gamma} |b|$. Nếu cả hai môđun đều nhỏ hơn $1$, gốc tọa độ là một *điểm hút*, và các đường cong là các parabol đi qua nó. Nếu cả hai đều lớn hơn $1$, nó là một *điểm đẩy*, và nếu một môđun nhỏ hơn $1$ còn môđun kia lớn hơn, nó là một *điểm yên ngựa*, với $\gamma < 0$ và các đường cong là các hypebol. Một trị riêng âm thêm vào một phép phản xạ: quỹ đạo nhảy từ phía này sang phía kia của trục ở mỗi bước, và các điểm của nó lần lượt nằm trên hai nhánh của đường cong. Một cặp trị riêng phức $r e^{\pm i\theta}$ cho một phép quay góc $\theta$ kết hợp với một phép co giãn hệ số $r$ trong các tọa độ thích hợp, và các quỹ đạo nằm trên các đường xoắn ốc. @fig:hgr-linear-types cho thấy sáu trường hợp.

::: figure fig:hgr-linear-types {fig=n10-hgr-linear-types panels=6 width=1.0}
Các quỹ đạo của sáu ánh xạ tuyến tính phẳng, với một mũi tên từ mỗi điểm tới ảnh của nó và các đường cong của @eq:hgr-invariant-curves (một đường xoắn ốc trong (f)) vẽ nét đứt. (a) Một điểm hút, $\operatorname{diag}(0.8, 0.5)$. (b) Một điểm đẩy, $\operatorname{diag}(1.25, 2)$. (c) Một điểm yên ngựa, $\operatorname{diag}(0.6, 1.5)$, với các quỹ đạo trên các hypebol. (d) Một điểm hút có phản xạ, $\operatorname{diag}(-0.8, 0.5)$, ở đó các quỹ đạo nhảy từ phía này sang phía kia. (e) Một điểm yên ngựa có phản xạ, $\operatorname{diag}(0.6, -1.5)$. (f) Một điểm hút xoắn ốc, $0.9$ lần phép quay góc $\pi/6$.
:::

Bức tranh của một ánh xạ là một tập các điểm, không phải các đường cong, và các đường cong của @eq:hgr-invariant-curves chỉ là một chỉ dẫn cho mắt. Khi $A = e^{B}$ là ánh xạ thời gian một của một dòng tuyến tính, quỹ đạo của ánh xạ là tập các điểm mà nghiệm của $x' = Bx$ đi qua tại các thời điểm nguyên. Một ánh xạ có một trị riêng âm nói chung không là một ánh xạ thời gian một như vậy, vì $e^{B}$ không có trị riêng thực âm nào có bội lẻ. Đây là dạng tuyến tính của lập luận trong @sec:orb-systems.

::: check chk:hgr-linear-maps
1. Trong các ma trận $\operatorname{diag}(2, 1)$, $\operatorname{diag}(3, \frac13)$ và ma trận với các hàng $(1, 1)$ và $(1, 0)$, những ma trận nào là hyperbolic? Tìm $E^s$ và $E^u$ cho các ma trận đó.
2. Với $A = \operatorname{diag}(\frac12, 4)$, tìm số mũ $\gamma$ trong @eq:hgr-invariant-curves và đường cong đi qua $(1, 1)$.
3. Vì sao ánh xạ $(x, y) \mapsto (y, -x/4)$ là một điểm hút? Mô tả các quỹ đạo của nó.
:::
