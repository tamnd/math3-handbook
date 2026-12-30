---
title: "Cắt một mặt nón"
source: content/S24-precalculus/04-conic-sections/01-con-slices.md
source_hash: "7583ac1a"
translator: agent
reviewed_by: ""
---

Lấy hai đường thẳng cắt nhau tại một điểm $V$, rồi quay một đường quanh đường kia. Đường thẳng quay quét nên một mặt gồm hai nửa gặp nhau tại $V$, giống như hai chiếc ốc quế kem nối với nhau ở đầu nhọn. Mặt này là mặt nón kép. Đường thẳng cố định là trục của nó, $V$ là đỉnh của nó, và mỗi vị trí của đường thẳng quay là một đường sinh của mặt nón. Góc $\alpha$ giữa một đường sinh và trục là nửa góc ở đỉnh của mặt nón. Trong mục này trục thẳng đứng, và $0^\circ < \alpha < 90^\circ$.

::: definition def:con-conic (Đường cônic)
Một **đường cônic**, hay gọn hơn là một cônic, là một đường cong mà một mặt phẳng cắt ra trên một mặt nón kép, với mặt phẳng không đi qua đỉnh.
:::

Nhát cắt qua đỉnh cho một vài đường cong nghèo nàn, mà ta sẽ gặp ở cuối mục. Mọi nhát cắt khác đều là cônic, và câu hỏi mở đầu là có những cônic nào.

## Độ nghiêng của mặt phẳng

Xoay hình vẽ để ta nhìn mặt nón từ bên cạnh, dọc theo một đường thẳng vuông góc với trục. Mặt nón trở thành một chữ X, hai đường sinh cắt nhau tại $V$, và một mặt phẳng nhìn theo cạnh trở thành một đường thẳng. @fig:con-opening được vẽ theo cách này. Đo độ nghiêng $\theta$ của mặt phẳng so với phương nằm ngang, với $0^\circ \le \theta \le 90^\circ$. Các đường sinh trong hình vẽ tạo với phương nằm ngang góc $90^\circ - \alpha$.

Ba trường hợp lộ ra ngay. Nếu $\theta < 90^\circ - \alpha$, mặt phẳng thoải hơn các đường sinh, và nó cắt mỗi đường sinh ở nửa trên của mặt nón: nhát cắt là một đường cong kín. Nếu $\theta = 90^\circ - \alpha$, mặt phẳng song song với một đường sinh và không bao giờ gặp đường sinh đó, nên nhát cắt chạy ra vô cực theo một hướng. Nếu $\theta > 90^\circ - \alpha$, mặt phẳng dốc hơn các đường sinh và gặp cả hai nửa của mặt nón, nên nhát cắt gồm hai mảnh. Để biết các đường cong này là gì, ta cần phương trình của chúng.

## Phương trình của một nhát cắt

Cho mặt phẳng đi qua điểm $D$ của trục ở độ cao $d > 0$ phía trên $V$, với độ nghiêng $\theta < 90^\circ$. Một mặt phẳng thẳng đứng đi qua $D$ chứa cả trục, nên nó đi qua $V$, và @prop:con-degenerate bên dưới mô tả nhát cắt của nó. Trong mặt phẳng, lấy $D$ làm gốc tọa độ. Cho trục $u$ chạy lên theo sườn dốc của mặt phẳng, và trục $v$ chạy ngang qua nó, nằm ngang và vuông góc với trục $u$. Khi đó một điểm $P$ của mặt phẳng có tọa độ $(u, v)$ nằm ở độ cao
$$ z = d + u \sin\theta $$
phía trên $V$. Khoảng cách từ nó đến trục của mặt nón là độ dài cạnh huyền của một tam giác vuông, với các cạnh góc vuông $u \cos\theta$ dọc theo hình chiếu cạnh và $v$ ngang qua nó. Vậy bình phương của khoảng cách này là $u^2 \cos^2\theta + v^2$.

Một điểm ở độ cao $z$ nằm trên mặt nón đúng khi khoảng cách từ nó đến trục bằng $k|z|$, trong đó $k = \tan\alpha$. Đây là định nghĩa của nửa góc ở đỉnh: một đường sinh ra xa trục thêm $\tan\alpha$ với mỗi đơn vị nó leo lên. Bình phương làm mất giá trị tuyệt đối, và điểm $P$ nằm trên mặt nón đúng khi
$$ u^2 \cos^2\theta + v^2 = k^2 (d + u \sin\theta)^2. $$

::: proposition prop:con-cut (Phương trình của một nhát cắt)
Trong tọa độ $(u, v)$ của mặt phẳng cắt, cônic có phương trình
$$ v^2 = A u^2 + B u + C, \qquad A = k^2 \sin^2\theta - \cos^2\theta, \quad B = 2k^2 d \sin\theta, \quad C = k^2 d^2. $$
Số $A$ âm khi $\theta < 90^\circ - \alpha$, bằng không khi $\theta = 90^\circ - \alpha$, và dương khi $\theta > 90^\circ - \alpha$.
:::

::: proof
Khai triển $(d + u \sin\theta)^2 = d^2 + 2du\sin\theta + u^2 \sin^2\theta$, và chuyển số hạng $u^2\cos^2\theta$ sang vế phải: ta được phương trình. Về dấu của $A$, để ý rằng $\theta$ và $90^\circ - \alpha$ đều nằm giữa $0^\circ$ và $90^\circ$, nơi hàm tang đồng biến. Nếu $\theta < 90^\circ$ thì $\cos\theta > 0$ và
$$ A = \cos^2\theta \left(k^2 \tan^2\theta - 1\right). $$
Vì $k \tan\theta > 0$, $A$ cùng dấu với $k\tan\theta - 1$, tức là với $\tan\theta - \tan(90^\circ - \alpha)$, bởi vì $\tan(90^\circ - \alpha) = \frac{1}{\tan\alpha} = \frac{1}{k}$. Nếu $\theta = 90^\circ$ thì $A = k^2 > 0$, và $90^\circ > 90^\circ - \alpha$.
:::

Với $\theta = 0$ mặt phẳng nằm ngang, $A = -1$, $B = 0$, và phương trình là $u^2 + v^2 = k^2 d^2$. Đây là đường tròn bán kính $kd$ tâm $D$, đúng như mong đợi. Với các độ nghiêng khác, ta hoàn thành bình phương theo $u$. @fig:con-curves vẽ bốn nhát cắt của @fig:con-opening, mỗi nhát vẽ trong mặt phẳng của chính nó.

::: figure fig:con-curves {fig=s24-con-curves width=0.95}
Bốn nhát cắt của @fig:con-opening trong tọa độ của mặt phẳng cắt, với nửa góc ở đỉnh $30^\circ$ và $d = 1$. (a) $\theta = 0^\circ$: đường tròn $u^2 + v^2 = \frac{1}{3}$. (b) $\theta = 40^\circ$: một đường cong kín, dài hơn theo sườn dốc. (c) $\theta = 60^\circ$: hệ số $A$ bằng 0, và đường cong là một parabol. (d) $\theta = 80^\circ$: hai nhánh, mỗi nhánh từ một nửa của mặt nón.
:::

::: example ex:con-three-cuts (Ba nhát cắt của một mặt nón)
Cho $\alpha = 30^\circ$, nên $k^2 = \frac{1}{3}$, và cho $d = 1$.

Với $\theta = 60^\circ$ ta được $A = \frac{1}{3}\cdot\frac{3}{4} - \frac{1}{4} = 0$ và $B = \frac{2}{3}\cdot\frac{\sqrt{3}}{2} = \frac{1}{\sqrt{3}}$. Phương trình là $v^2 = \frac{u}{\sqrt{3}} + \frac{1}{3}$, hay $u = \sqrt{3}\,v^2 - \frac{1}{\sqrt{3}}$. Đây là một parabol mở về phía $u$ dương, có đỉnh tại $u = -\frac{1}{\sqrt{3}} \approx -0.58$. Nó là $y = ax^2$ của S15 với hai trục đổi chỗ và tịnh tiến.

Với $\theta = 40^\circ$ ta được $A \approx -0.449$, một số âm. Hoàn thành bình phương, $v^2 + 0.449\,(u - 0.477)^2 \approx 0.436$. Mỗi bình phương trong hai bình phương không vượt quá 0.436, nên đường cong kín và bị chặn: $u$ chạy từ khoảng $-0.51$ đến $1.46$, và $v$ từ khoảng $-0.66$ đến $0.66$.

Với $\theta = 80^\circ$ ta được $A \approx 0.293$, và hoàn thành bình phương cho $0.293\,(u + 1.120)^2 - v^2 \approx 0.034$. Bây giờ $(u + 1.120)^2$ phải ít nhất khoảng $0.117$, nên $u$ ít nhất là $-0.78$ hoặc nhiều nhất là $-1.46$: hai nhánh, với một khoảng trống giữa chúng.
:::

Ba phương trình của @ex:con-three-cuts là những khuôn mẫu của cả chương. Một tổng hai bình phương bằng một số dương, $p(u - u_0)^2 + v^2 = r$, cho một đường cong kín. Một hiệu hai bình phương, $p(u - u_0)^2 - v^2 = r$, cho hai nhánh. Một bình phương bằng một biểu thức bậc nhất cho một parabol. Ba mục tiếp theo đặt tên cho hai đường cong đầu, đường elip và đường hypebol, và cho chúng những định nghĩa không nhắc đến mặt nón.

::: pitfall pit:con-circle-only (Không phải nhát cắt kín nào cũng là đường tròn)
Nhát cắt của một mặt nón bởi một mặt phẳng nghiêng không phải là đường tròn, dù mọi nhát cắt nằm ngang đều là đường tròn. Trong @ex:con-three-cuts, nhát cắt với $\theta = 40^\circ$ dài khoảng $1.97$ và rộng $1.32$. Tâm của nó, ở chính giữa chiều dài tại $u_0 \approx 0.477$, không phải là điểm $D$ nơi mặt phẳng gặp trục của mặt nón.
:::

## Các nhát cắt qua đỉnh

Nếu mặt phẳng đi qua $V$ thì $d = 0$, và phương trình trở thành $v^2 = A u^2$.

::: proposition prop:con-degenerate (Các nhát cắt qua đỉnh)
Một mặt phẳng qua đỉnh cắt mặt nón kép tại một điểm duy nhất nếu $\theta < 90^\circ - \alpha$, theo một đường thẳng nếu $\theta = 90^\circ - \alpha$, và theo hai đường thẳng cắt nhau tại $V$ nếu $\theta > 90^\circ - \alpha$.
:::

::: proof
Nếu $A < 0$ thì $v^2 = Au^2$ buộc $v^2 \le 0$ và $Au^2 \ge 0$, nên $u = v = 0$. Nếu $A = 0$ thì $v = 0$, tức là trục $u$. Nếu $A > 0$ thì $v = \pm\sqrt{A}\,u$, hai đường thẳng qua gốc tọa độ của mặt phẳng, chính là $V$.
:::

@fig:con-degenerate vẽ ba trường hợp này. Chúng là giới hạn của bốn cônic khi mặt phẳng trượt xuống đến đỉnh. Đường tròn và đường elip co lại thành một điểm, parabol khép lại thành một đường thẳng, và đường hypebol dẹt xuống thành một cặp đường thẳng. Ta gọi các giới hạn này là cônic suy biến. Chúng trở lại trong @sec:con-general, nơi một phương trình trông giống một cônic hóa ra là một trong số chúng.

::: figure fig:con-degenerate {fig=s24-con-degenerate width=0.85}
Các mặt phẳng qua đỉnh. (a) Một mặt phẳng thoải chỉ gặp mặt nón tại $V$. (b) Một mặt phẳng chứa một đường sinh tiếp xúc với mặt nón dọc theo đường thẳng đó. (c) Một mặt phẳng dốc hơn cắt cả hai nửa theo hai đường thẳng qua $V$.
:::

::: check chk:con-slices
1. Một mặt nón kép có nửa góc ở đỉnh $45^\circ$. Với những độ nghiêng $\theta$ nào thì nhát cắt là một đường elip, một parabol, một đường hypebol?
2. Cho $\alpha = 45^\circ$, $d = 2$ và $\theta = 30^\circ$. Tìm phương trình của nhát cắt, và xác định đó là loại đường cong nào.
3. Vì sao một nhát cắt nằm ngang của mặt nón là một đường tròn? Trả lời từ phương trình và từ hình vẽ.
4. Một mặt phẳng qua đỉnh có $\theta = 70^\circ$, và $\alpha = 30^\circ$. Nhát cắt là gì?
:::
