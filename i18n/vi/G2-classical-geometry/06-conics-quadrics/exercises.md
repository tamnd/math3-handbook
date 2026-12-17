---
title: Bài tập
source: content/G2-classical-geometry/06-conics-quadrics/exercises.md
source_hash: "06c291b3"
translator: agent
reviewed_by: ""
---

::: exercise exr:cnq-type-ellipse {level=1}
Chứng tỏ rằng $3x^2 + 2xy + 3y^2 = 1$ là một elip. Tìm các trục của nó và độ dài các bán trục của nó.
:::

::: exercise exr:cnq-ecc-axes {level=1}
Một elip có các bán trục $a = 13$ và $b = 5$. Tìm tâm sai của nó và khoảng cách giữa các tiêu điểm của nó. Những elip nào có $e = 1/2$?
:::

::: exercise exr:cnq-parabola-matrix {level=1}
Viết các ma trận $A$ và $\hat A$ của parabol $y = x^2 + 2x$. Tính $\det A$ và $\det \hat A$, và kiểm tra loại bằng bảng của @thm:cnq-affine-classification.
:::

::: exercise exr:cnq-degenerate-family {level=1}
Với $t$ nào thì cônic $x^2 - y^2 + 2x + t$ suy biến? Tìm các đường thẳng của nó với $t$ này.
:::

::: exercise exr:cnq-normal-form {level=2}
Tìm tâm, các trục và dạng chuẩn Euclid của cônic $x^2 + 4xy + y^2 - 6x - 6y + 8$. Kiểm tra đáp số của bạn bằng các bất biến của @prop:cnq-invariants.
:::

::: exercise exr:cnq-five-concrete {level=2}
Tìm cônic đi qua $(0, 0)$, $(1, 0)$, $(0, 1)$, $(2, 1)$, $(1, 2)$, và loại của nó.
:::

::: exercise exr:cnq-hyperboloid-lines {level=2}
Tìm hai đường thẳng của mặt hyperboloid $x^2 + y^2 - z^2 = 1$ đi qua điểm $(1, 1, 1)$, bằng công thức của $u_\pm$ trong chứng minh của @thm:cnq-rulings. Kiểm tra rằng mỗi đường thẳng nằm trong mặt.
:::

::: exercise exr:cnq-hyperbola-reflect {level=2}
Cho $P$ là một điểm của một hypebol với các tiêu điểm $F_1$ và $F_2$. Chứng minh rằng tiếp tuyến tại $P$ chia đôi góc $F_1 P F_2$. Làm theo chứng minh phần 1 của @prop:cnq-reflective.
:::

::: exercise exr:cnq-two-spheres {level=3}
Cho $\Pi$ cắt một nửa của mặt nón $K$ theo một elip, như trong @thm:cnq-dandelin. Chứng tỏ rằng có hai mặt cầu Dandelin, mỗi mặt ở một phía của $\Pi$, tiếp xúc với $\Pi$ tại $F_1$ và $F_2$. Chứng minh rằng $|PF_1| + |PF_2|$ như nhau với mọi điểm $P$ của elip, và bằng độ dài đoạn của một đường thẳng của mặt nón nằm giữa hai đường tròn tiếp xúc.
:::

::: exercise exr:cnq-invariant-shape {level=3}
Chứng minh rằng diện tích của elip $q = 0$ là
$$ \frac{\pi \, |\det \hat A|}{(\det A)^{3/2}} . $$
Trước hết chứng tỏ rằng vế phải không thay đổi qua $q \mapsto \lambda q$ hay qua một phép đẳng cự. Kiểm tra công thức trên @ex:cnq-euclidean.
:::

::: exercise exr:cnq-ruling-meet {level=3}
Chứng minh rằng hai đường thẳng phân biệt của cùng một họ đường sinh thẳng của mặt hyperboloid $x^2 + y^2 - z^2 = 1$ chéo nhau, và hai đường thẳng của hai họ khác nhau thì cắt nhau hoặc song song. Những cặp nào song song?
:::

::: exercise exr:cnq-no-lines {level=3}
Chứng minh rằng mặt hyperboloid hai tầng $x^2 + y^2 - z^2 + 1 = 0$ và mặt paraboloid eliptic $z = x^2 + y^2$ không chứa đường thẳng nào.
:::

::: exercise exr:cnq-compute-five {level=3 compute=true}
Chọn năm điểm với tọa độ nguyên ngẫu nhiên trong $[-10, 10]$, mười nghìn lần. Dùng gói examples/G2/conic để tìm cônic đi qua chúng và loại của nó. Tỉ lệ các cônic là elip, hypebol và parabol là bao nhiêu? Với mỗi cônic không suy biến, kiểm tra bằng `Meets` rằng tiếp tuyến tại $P_1$ cắt nó một lần.
:::

::: exercise exr:cnq-cylinder {level=4 source=dandelin1822}
Phương pháp của Dandelin cũng dùng được cho một mặt trụ. Cho một mặt phẳng tạo góc $\beta \in (0, \pi/2)$ với trục của mặt trụ $x^2 + y^2 = r^2$. Chứng minh bằng hai mặt cầu bán kính $r$ rằng thiết diện là một elip có các tiêu điểm tại các tiếp điểm, các bán trục $r$ và $r / \sin\beta$ và tâm sai $\cos\beta$. So sánh với tâm sai $\cos\beta / \cos\alpha$ của mặt nón.
:::

::: exercise exr:cnq-apollonius {level=4 source=heath1896}
Đặt gốc tọa độ tại một đỉnh của một cônic, với trục $x$ dọc theo trục của nó. Chứng tỏ rằng parabol $y^2 = 2px$ có dạng $y^2 = \ell x$, còn elip và hypebol của @sec:cnq-conics có các dạng $y^2 = \ell x - (\ell / d) x^2$ và $y^2 = \ell x + (\ell / d) x^2$, với $\ell = 2b^2/a$ và $d = 2a$. Vậy $y^2$ bằng diện tích $\ell x$ của hình chữ nhật có các cạnh $\ell$ và $x$ với parabol, thiếu hụt so với diện tích đó với elip và vượt quá nó với hypebol. Hãy đọc trong bản của Heath cách Apollonius đặt tên ba đường cong từ điều này.
:::

::: exercise exr:cnq-sylvester {level=4 source=sylvester1852}
Tiêu đề bài báo của Sylvester nói về các phép thế trực giao thực. Chứng tỏ rằng một phép thế trực giao đưa một dạng toàn phương về dạng đường chéo, nhưng chỉ có dấu của các phần tử đường chéo là cố định. Chứng minh rằng hai dạng đường chéo $\sum_i d_i y_i^2$ và $\sum_i e_i z_i^2$, liên hệ với nhau bởi một phép thế tuyến tính khả nghịch, có cùng số hệ số dương và cùng số hệ số âm. So sánh chứng minh của bạn với chứng minh của Sylvester.
:::

## Cùng trao đổi

- Người Hy Lạp định nghĩa cônic là thiết diện của một mặt nón, chương trình phổ thông định nghĩa chúng bằng tiêu điểm, và chương này bằng phương trình bậc hai. Mỗi định nghĩa làm cho điều gì trở nên dễ, và nó che giấu điều gì?
- Vì sao năm điểm xác định một cônic nhưng chín điểm xác định một đường cong bậc ba? Hãy đếm các hệ số.
- Dự án: viết một chương trình vẽ một cônic từ sáu hệ số của nó. Điều gì trục trặc gần một cônic suy biến?
