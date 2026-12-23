---
title: "Một công thức cho diện tích"
source: content/N20-geometric-measure-theory/03-area-coarea/01-arco-opening.md
source_hash: "bebca393"
translator: agent
reviewed_by: ""
---

Độ dài của một đường cong là cận trên đúng của độ dài các đường gấp khúc nội tiếp nó (@def:arc-length). Với một mặt, người ta muốn dùng các khối đa diện nội tiếp theo cùng cách đó. Schwarz phát hiện rằng cách này thất bại với một mặt trụ.

::: example ex:arco-lantern (Diện tích của các đèn lồng)
Lấy mặt trụ có bán kính $1$ và chiều cao $1$. [[schwarz-lantern|Đèn lồng]] với $m$ cạnh và $n$ dải có $m$ đỉnh trên mỗi đường tròn trong $n + 1$ đường tròn cách đều nhau. Mỗi đường tròn được xoay so với đường tròn ngay dưới nó nửa bước, tức là góc $\frac{\pi}{m}$. Giữa hai đường tròn có $2m$ tam giác bằng nhau. Mỗi tam giác có đáy $2 \sin \frac\pi m$ và chiều cao $\sqrt{ n^{-2} + (1 - \cos \frac\pi m)^2 }$. Vậy diện tích là
$$ A(m, n) = 2m \sin \tfrac\pi m \, \sqrt{ 1 + n^2 \big( 1 - \cos \tfrac\pi m \big)^2 } , $$ {#eq:arco-lantern}
như trong @prop:schwarz-lantern. Với $m = 10$ cạnh, ta được $A(10, 10) = 6.88$ và $A(10, 100) = 30.87$. Mặt trụ có diện tích $2\pi = 6.28$ (tất cả đã làm tròn).

Với $m$ cố định, diện tích tiến tới $\infty$ theo $n$. Không điểm nào của đèn lồng cách mặt trụ quá $1 - \cos \frac\pi m$. Vậy một khối đa diện có thể ở gần mặt trụ tùy ý mà vẫn có diện tích lớn tùy ý.
:::

Sai ở đâu? Khi có nhiều dải, các tam giác gần như nằm ngang, còn mặt trụ thì thẳng đứng. Các điểm của khối đa diện ở gần các điểm của mặt trụ, nhưng các mặt phẳng tiếp xúc của nó thì không. Một định nghĩa của diện tích phải nhìn thấy các mặt phẳng tiếp xúc, nên nó phải dùng đạo hàm.

Độ đo Hausdorff cho một định nghĩa thứ hai của diện tích. Nó chỉ dùng khoảng cách và không dùng ánh xạ nào cả. Định lý chính của chương này nói rằng hai định nghĩa cho cùng kết quả. Cho một ánh xạ Lipschitz $f$ từ $\mathbb{R}^m$ vào một không gian có số chiều ít nhất $m$. Khi đó độ đo $\mathcal{H}^m$ của ảnh là tích phân của một nhân tử $Jf$ lấy từ $Df$. Có một điều kiện: $f$ phải là đơn ánh.

## Các điểm được đạt tới hai lần

Cho $f(z) = z^2$ trên hình tròn đơn vị $D$ của mặt phẳng $\mathbb{C} = \mathbb{R}^2$. Ảnh lại là $D$, với diện tích $\pi$. Nhưng mỗi $y \ne 0$ trong $D$ có hai căn bậc hai trong $D$. Nếu ta cắt $D$ thành các mảnh nhỏ và cộng diện tích các ảnh của chúng, ta đếm mỗi điểm của ảnh hai lần, và tổng là $2\pi$.

Vậy tích phân của nhân tử địa phương không thể là diện tích của ảnh. Nó là diện tích *tính cả số bội*,
$$ \int \big( \text{số điểm của } A \text{ nằm trên } y \big) \, d\mathcal{H}^m(y) . $$ {#eq:arco-multiplicity}
Đây là điều mà công thức diện tích nói cho mọi tập đo được $A$ và mọi ánh xạ Lipschitz. Ta không đòi hỏi $f$ là đơn ánh hay trơn, cũng không đòi hỏi $Df$ là đơn ánh.

Trong @eq:arco-multiplicity, số ở bên trong là $\mathcal{H}^0(A \cap f^{-1}(y))$. Nếu không gian đích có số chiều $k$ nhỏ hơn số chiều $n$ của miền xác định, thì nói chung $A \cap f^{-1}(y)$ là một tập có số chiều $n - k$. Công thức đối diện tích có cùng dạng, với $\mathcal{H}^{n-k}$ thay cho $\mathcal{H}^0$.

::: check chk:arco-opening
1. Cho $m = n$ trong @eq:arco-lantern. Giới hạn của $A(n, n)$ khi $n \to \infty$ là gì?
2. Vì sao không đường gấp khúc nội tiếp nào của một đường cong dài hơn đường cong đó?
3. Với $f(z) = z^3$ trên hình tròn đơn vị, giá trị của @eq:arco-multiplicity với $A = D$ là bao nhiêu?
:::
