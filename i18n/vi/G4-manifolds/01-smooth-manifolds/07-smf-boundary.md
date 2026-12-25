---
title: Đa tạp có biên
source: content/G4-manifolds/01-smooth-manifolds/07-smf-boundary.md
source_hash: "2256890a"
translator: agent
reviewed_by: ""
---

Đĩa đóng không phải là một đa tạp: một điểm trên đường tròn mép của nó không có lân cận nào đồng phôi với một tập mở của $\mathbb{R}^2$. Gần một điểm mép, nó trông như một mảnh của nửa mặt phẳng. Định lý Stokes ở Chương 9 cần những không gian như vậy, vì nó liên hệ một tích phân trên một miền với một tích phân trên mép của miền đó.

## Nửa không gian

::: definition def:smf-half-space (Nửa không gian trên đóng)
**Nửa không gian trên đóng** có số chiều $n \ge 1$ là
$$ \mathbb{H}^n = \{ (x^1, \dots, x^n) \in \mathbb{R}^n : x^n \ge 0 \} , $$
với tôpô con. Phần trong của nó trong $\mathbb{R}^n$ là tập $x^n > 0$, và biên của nó là siêu phẳng $x^n = 0$, mà ta viết là $\partial \mathbb{H}^n$ và đồng nhất với $\mathbb{R}^{n-1}$.
:::

::: lean def:smf-half-space
:::

Các tập mở của $\mathbb{H}^n$ là các tập $O \cap \mathbb{H}^n$ với $O$ mở trong $\mathbb{R}^n$. Một tập như vậy có thể chứa các điểm của $\partial \mathbb{H}^n$, như nửa đĩa $\{ \lVert \mathbf{x} \rVert < 1, x^n \ge 0 \}$. Một ánh xạ trên tập đó cần một nghĩa của tính trơn tại các điểm này, nơi không có quả cầu nhỏ nào nằm gọn trong miền.

Một ánh xạ $F$ từ một tập $A \subseteq \mathbb{R}^n$ vào $\mathbb{R}^k$ là trơn khi mỗi điểm của $A$ có một lân cận mở $O$ trong $\mathbb{R}^n$ và một ánh xạ trơn $\tilde F \colon O \to \mathbb{R}^k$ trùng với $F$ trên $O \cap A$. Với một tập mở $A$ của $\mathbb{R}^n$, đây là nghĩa thông thường. Với một ánh xạ trên một tập mở của $\mathbb{H}^n$, các đạo hàm riêng của $\tilde F$ tại một điểm của $\partial \mathbb{H}^n$ là giới hạn của các tỉ sai phân của $F$ từ bên trong $\mathbb{H}^n$. Vì vậy chúng không phụ thuộc vào cách mở rộng.

## Bản đồ có mép

::: definition def:smf-manifold-with-boundary (Đa tạp có biên)
Về mặt tôpô, một **đa tạp có biên** có số chiều $n$ là một không gian Hausdorff, đếm được thứ hai $M$ trông giống $\mathbb{H}^n$ về mặt địa phương. Nghĩa là, mỗi điểm của $M$ có một lân cận mở $U$ với một phép đồng phôi $\varphi$ từ $U$ lên một tập mở của $\mathbb{H}^n$. Một cặp $(U, \varphi)$ như vậy là một bản đồ của $M$. Một tập bản đồ trơn của $M$ là một họ các bản đồ phủ $M$, với các ánh xạ chuyển trơn theo nghĩa trên. Một đa tạp trơn có biên là một không gian như vậy cùng với một tập bản đồ trơn cực đại.
:::

::: lean def:smf-manifold-with-boundary
:::

Mỗi điểm của một $n$-đa tạp có một bản đồ lên một quả cầu mở của $\mathbb{R}^n$, và một phép tịnh tiến đưa quả cầu vào tập mở $x^n > 0$ của $\mathbb{H}^n$. Vậy mỗi đa tạp là một đa tạp có biên. Các kết quả của @sec:smf-atlases vẫn đúng với cùng chứng minh: mỗi tập bản đồ trơn nằm trong đúng một tập bản đồ tối đại.

::: definition def:smf-boundary (Biên và phần trong)
Cho $M$ là một đa tạp có biên. Một điểm $p \in M$ là một điểm trong nếu có một bản đồ tại $p$ đưa nó vào phần trong $x^n > 0$ của $\mathbb{H}^n$, và là một điểm biên nếu có một bản đồ đưa nó vào $\partial \mathbb{H}^n$. **Biên của đa tạp** $M$ là tập $\partial M$ các điểm biên của nó. **Phần trong của đa tạp** $M$ là tập $\operatorname{Int} M$ các điểm trong của nó.
:::

::: lean def:smf-boundary
:::

Các từ này khác với biên và phần trong của một tập con trong tôpô, vốn phụ thuộc vào một không gian bao quanh tập con đó. Đĩa mở, xem là một tập con của $\mathbb{R}^2$, có biên tôpô là đường tròn. Xem là một đa tạp, nó có biên rỗng, vì ánh xạ đồng nhất là một bản đồ vào $\mathbb{R}^2$. Với đĩa đóng $\bar D$, hai nghĩa cho cùng một đường tròn, nhưng vì một lý do cần chứng minh: @ex:smf-closed-ball.

Một điểm có thể vừa là điểm trong vừa là điểm biên không? Khi đó một bản đồ sẽ đưa nó vào $x^n > 0$ và một bản đồ thứ hai đưa nó vào $\partial \mathbb{H}^n$. Ánh xạ chuyển sẽ là một phép đồng phôi từ một tập mở của $\mathbb{R}^n$ lên một lân cận trong $\mathbb{H}^n$ của một điểm thuộc $\partial \mathbb{H}^n$. Điều này không thể xảy ra. Với đa tạp trơn, Chương 2 chứng minh điều đó bằng định lý hàm ngược, và với đa tạp tôpô, G5 chứng minh nó bằng các công cụ của tính bất biến của số chiều. Ta dùng nó ngay bây giờ.

::: theorem thm:smf-boundary-manifold (Biên là một đa tạp) {lean="none: Mathlib có phần trong và biên của một đa tạp, nhưng không có cấu trúc trơn của biên"}
Cho $M$ là một $n$-đa tạp trơn có biên, $n \ge 2$. Khi đó $M = \operatorname{Int} M \cup \partial M$, một hợp rời. Phần trong $\operatorname{Int} M$ mở trong $M$, và nó là một $n$-đa tạp trơn. Biên $\partial M$ đóng trong $M$, và nó là một đa tạp trơn không có biên với số chiều $n - 1$, với các bản đồ
$$ \big( U \cap \partial M, \ \varphi|_{U \cap \partial M} \big) $$
với $(U, \varphi)$ chạy qua các bản đồ của $M$, trong đó ta đọc $\varphi(U \cap \partial M) \subseteq \partial \mathbb{H}^n = \mathbb{R}^{n-1}$.
:::

::: proof
Mỗi điểm nằm trong một bản đồ, bản đồ này đưa nó vào $x^n > 0$ hoặc vào $x^n = 0$. Vậy mỗi điểm là điểm trong hoặc điểm biên, và không phải cả hai, theo nhận xét trước định lý. Cũng vì lý do đó, một bản đồ $(U, \varphi)$ đưa các điểm biên của $U$ vào $\partial \mathbb{H}^n$ và các điểm trong vào $x^n > 0$: vậy $U \cap \partial M = \varphi^{-1}(\partial \mathbb{H}^n)$. Tập $\operatorname{Int} M \cap U = \varphi^{-1}(\{ x^n > 0 \})$ mở trong $U$. Vậy $\operatorname{Int} M$ mở trong $M$, và $\partial M$ đóng. Các bản đồ thu hẹp trên $\operatorname{Int} M$ đi lên các tập mở của $\mathbb{R}^n$, nên $\operatorname{Int} M$ là một đa tạp trơn.

Thu hẹp của $\varphi$ trên $U \cap \partial M$ là một phép đồng phôi lên $\varphi(U) \cap \partial \mathbb{H}^n$, vốn mở trong $\mathbb{R}^{n-1}$. Các bản đồ này phủ $\partial M$, và $\partial M$ Hausdorff và đếm được thứ hai vì nó là một không gian con của $M$. Một ánh xạ chuyển của hai bản đồ thu hẹp là thu hẹp trên một tập mở của $\mathbb{R}^{n-1}$ của một ánh xạ chuyển của $M$. Ánh xạ đó trơn, nên nó có các mở rộng trơn địa phương, và thu hẹp của chúng trên $\mathbb{R}^{n-1}$ là trơn.
:::

Với $n = 1$, cùng chứng minh đó cho thấy $\partial M$ là một tập điểm rời rạc, một đa tạp có số chiều $0$. Đoạn đóng $[0, 1]$ có biên $\{ 0, 1 \}$.

## Ví dụ

::: example ex:smf-closed-ball (Quả cầu đóng)
Cho $\bar B^n$ là quả cầu đơn vị đóng của $\mathbb{R}^n$. Trên quả cầu mở, ta dùng bản đồ đồng nhất. Gần mặt cầu, ta dùng bán kính làm tọa độ cuối cùng. Cho $(W, \psi)$ là một bản đồ của mặt cầu $S^{n-1}$, chẳng hạn một bản đồ chiếu nổi. Trên tập các điểm $\mathbf{x} \ne \mathbf{0}$ của $\bar B^n$ với $\mathbf{x}/\lVert \mathbf{x} \rVert \in W$, cho
$$ \varphi(\mathbf{x}) = \big( \psi(\mathbf{x}/\lVert \mathbf{x} \rVert), \ 1 - \lVert \mathbf{x} \rVert \big) \in \mathbb{R}^{n-1} \times [0, 1) \subseteq \mathbb{H}^n . $$
Nghịch đảo của nó là $(\mathbf{u}, t) \mapsto (1 - t)\psi^{-1}(\mathbf{u})$. Cả hai ánh xạ đều trơn, vì là hợp của các ánh xạ trơn trên các tập mở của $\mathbb{R}^n \setminus \{ \mathbf{0} \}$ và của $\mathbb{R}^n$. Vậy các bản đồ này và bản đồ đồng nhất tạo thành một tập bản đồ trơn, và $\partial \bar B^n = S^{n-1}$, vì các bản đồ đưa mặt cầu đơn vị tới $t = 0$.
:::

@fig:smf-boundary cho thấy một bản đồ của đĩa đóng $\bar B^2$ tại một điểm mép, và một bản đồ của xuyến đặc.

::: figure fig:smf-boundary {fig=g4-smf-boundary width=1.0}
Bản đồ của các đa tạp có biên. Một mảnh tô bóng của đĩa đóng tại mép của nó đi lên một nửa đĩa của nửa mặt phẳng $\mathbb{H}^2$, với mép nằm trên đường thẳng $x^2 = 0$. Một mảnh của xuyến đặc tại mặt ngoài của nó đi lên một hình hộp đặt trên đáy $\partial \mathbb{H}^3$ của nửa không gian.
:::

Dưới đây là thêm vài ví dụ, phần chi tiết để lại cho bài tập.

1. Bán cầu trên đóng $\{ \mathbf{x} \in S^2 : z \ge 0 \}$. Gần một điểm của xích đạo với $x > 0$, ánh xạ $(x, y, z) \mapsto (y, z)$ là một bản đồ vào $\mathbb{H}^2$. Biên của nó là xích đạo.
2. Tích $M \times [0, 1]$ của một đa tạp không có biên $M$ và một đoạn. Các bản đồ của nó là tích của các bản đồ của $M$ với các bản đồ của $[0, 1]$. Biên của nó là $M \times \{ 0 \} \cup M \times \{ 1 \}$.
3. Xuyến đặc $S^1 \times \bar B^2$. Biên của nó là mặt xuyến $S^1 \times S^1$.

::: pitfall
Hình vuông đóng $[0, 1]^2$ là một đa tạp tôpô có biên, vì nó đồng phôi với đĩa đóng. Nhưng trong $\mathbb{R}^2$, nó không phải là một đa tạp trơn có biên theo cách tự nhiên. Tại một góc, nó trông như một phần tư mặt phẳng $\{ x \ge 0, y \ge 0 \}$, và không có vi phôi nào của một lân cận của $0$ trong $\mathbb{R}^2$ đưa một phần tư mặt phẳng lên một nửa mặt phẳng. Vi phân của nó tại $0$ sẽ đưa phần tư mặt phẳng lên một nửa mặt phẳng. Nhưng một ánh xạ tuyến tính khả nghịch đưa phần tư mặt phẳng lên một hình quạt có góc nhỏ hơn $\pi$. Tích của hai đa tạp có biên, chẳng hạn $[0, 1] \times [0, 1]$, cũng có góc theo cách đó. Một số sách, và Mathlib, dùng đa tạp có góc, với các bản đồ đi vào các tập $\{ x^1 \ge 0, \dots, x^k \ge 0 \}$. G4 không phát triển chúng. Chương 9 phát biểu dạng của định lý Stokes cho phép có góc, để nó áp dụng được cho một hình lập phương.
:::

::: check chk:smf-boundary
1. Nửa khoảng $[0, 1)$ có phải là một đa tạp có biên không? Biên của nó là gì?
2. Biên của hình vành khăn đóng $\{ 1 \le \lVert \mathbf{x} \rVert \le 2 \}$ trong $\mathbb{R}^2$ là gì?
3. Những điểm nào của quả cầu đóng $\bar B^3$ là điểm trong của đa tạp, và những điểm nào là điểm biên?
:::
