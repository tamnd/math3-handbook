---
title: Nguyên lý đối hợp
source: content/D2-combinatorics/01-involutions/05-invol-garsia-milne.md
source_hash: "bac392d5"
translator: agent
reviewed_by: ""
---

Giả sử hai tập có dấu $A$ và $B$ có cùng tổng có dấu, và mỗi tập có một phép đối hợp đổi dấu chỉ có các điểm bất động dương. Khi đó hai tập điểm bất động có cùng kích thước, theo @thm:invol-signed-sum. Nhưng chứng minh không cho một ánh xạ nào giữa chúng. Garsia và Milne đã tìm ra một cách để dựng một ánh xạ như vậy [@garsiamilne1981a]. Phương pháp của họ nhận hai phép đối hợp và một song ánh giữa hai tập đầy đủ, và trả về một song ánh giữa các điểm bất động.

## Nguyên lý

::: theorem thm:invol-garsia-milne (Nguyên lý đối hợp) {lean="none: the iteration of four maps and its termination is a long proof"}
Cho $A$ và $B$ là các tập có dấu hữu hạn, và cho $f: A \to B$ là một song ánh với $\operatorname{sgn} f(a) = \operatorname{sgn} a$ với mọi $a$. Cho $\alpha$ và $\beta$ là các phép đối hợp đổi dấu của $A$ và của $B$ có các điểm bất động đều dương. Với $a \in \operatorname{Fix} \alpha$, áp dụng $f$, rồi lần lượt các ánh xạ $\beta$, $f^{-1}$, $\alpha$, $f$, cho đến lần đầu tiên một phần tử của $\operatorname{Fix} \beta$ xuất hiện sau một bước $f$. Quá trình này dừng, và ánh xạ $\Phi$ gửi $a$ tới phần tử đó là một song ánh $\operatorname{Fix} \alpha \to \operatorname{Fix} \beta$.
:::

Cách dựng này là **nguyên lý đối hợp**. Viết bằng ký hiệu, quá trình tính $b_1 = f(a)$ rồi $b_{t+1} = f(\alpha(f^{-1}(\beta(b_t))))$ chừng nào $b_t \notin \operatorname{Fix} \beta$.

::: proof
Dựng một đồ thị $G$ có các đỉnh là các phần tử của $A$ và của $B$, xem như hai tập rời nhau. Nối $a$ với $f(a)$ với mỗi $a \in A$, bằng một cạnh $f$. Nối $a$ với $\alpha(a)$ khi $a \neq \alpha(a)$, và $b$ với $\beta(b)$ khi $b \neq \beta(b)$. Mỗi đỉnh nằm trên đúng một cạnh $f$, vì $f$ là một song ánh. Nó nằm trên thêm một cạnh nữa, trừ khi nó là một điểm bất động của $\alpha$ hay của $\beta$. Vậy các điểm bất động có bậc 1 và mọi đỉnh khác có bậc 2. Một đồ thị hữu hạn với các bậc như vậy là một hợp rời của các chu trình và các đường đi, và các đầu mút của các đường đi đúng là các điểm bất động.

Bắt đầu tại $a \in \operatorname{Fix} \alpha$. Cạnh duy nhất của nó là cạnh $f$, nên việc đi dọc đường đi của nó là bắt buộc: nó dùng các cạnh $f$, $\beta$, $f^{-1}$, $\alpha$, $f$, và cứ thế, như trong phát biểu. Đồ thị hữu hạn, nên cuộc đi tới được đầu mút kia của đường đi, một điểm bất động. Ta chỉ ra rằng đầu mút này nằm trong $B$.

Các cạnh $f$ giữ nguyên dấu, và các cạnh khác đảo dấu. Cuộc đi bắt đầu tại một phần tử dương của $A$. Sau các bước $f$ và $\beta$ nó ở tại một phần tử âm của $B$, rồi tại một phần tử âm của $A$ sau $f^{-1}$, và tại một phần tử dương của $A$ sau $\alpha$. Vậy nó chỉ tới $A$ tại các phần tử âm, bằng một bước $f^{-1}$. Một điểm bất động của $\alpha$ là dương, nên cuộc đi không bao giờ kết thúc trong $A$. Nó kết thúc tại một điểm bất động của $\beta$, tới được bằng một bước $f$, và đó là $\Phi(a)$.

Mỗi đường đi có hai đầu mút, nên các đường đi bắt đầu trong $\operatorname{Fix} \alpha$ kết thúc trong $\operatorname{Fix} \beta$, và cùng lập luận đó từ phía $B$ chỉ ra rằng mỗi đường đi bắt đầu trong $\operatorname{Fix} \beta$ kết thúc trong $\operatorname{Fix} \alpha$. Vậy các đường đi ghép hai tập điểm bất động với nhau, và $\Phi$ là một song ánh. Nghịch đảo của nó đi ngược lại cùng đường đi đó.
:::

Chứng minh cũng cho thấy không bước nào lặp lại: cuộc đi đi theo một đường đi, nên nó ghé mỗi phần tử nhiều nhất một lần. Vậy số bước nhiều nhất là $\lvert A \rvert$, nhưng nó có thể lớn.

## Một ví dụ

Sau đây là một trường hợp nhỏ mà bạn có thể theo dõi bằng tay. Cho $A$ và $B$ đều là tập các tập con của $[5]$ có nhiều nhất hai phần tử, với dấu $(-1)^{\lvert S \rvert}$. Trên $A$, cho $\alpha$ bật tắt 5, như trong @prop:invol-alternating-binomial. Trên $B$, cho $\beta$ bật tắt 1 theo cùng cách đó. Các điểm bất động của $\alpha$ là sáu tập con hai phần tử của $\{1, 2, 3, 4\}$, và các điểm bất động của $\beta$ là sáu tập con hai phần tử của $\{2, 3, 4, 5\}$. Cho $f$ cộng 2 vào mỗi phần tử theo modulo 5, với các giá trị $1, \dots, 5$. Nó giữ nguyên kích thước, nên nó giữ nguyên dấu.

Bắt đầu với $\{3, 4\} \in \operatorname{Fix} \alpha$. Khi đó $f$ cho $\{5, 1\}$, chứa 1, nên nó không bất động dưới $\beta$. Quá trình tiếp tục:
$$ \{3, 4\} \xrightarrow{\;f\;} \{1, 5\} \xrightarrow{\;\beta\;} \{5\} \xrightarrow{\;f^{-1}\;} \{3\} \xrightarrow{\;\alpha\;} \{3, 5\} \xrightarrow{\;f\;} \{2, 5\} . $$
Tập $\{2, 5\}$ có hai phần tử và không chứa 1, nên nó bất động dưới $\beta$, và $\Phi(\{3, 4\}) = \{2, 5\}$. @fig:invol-garsia-milne vẽ chuỗi này.

::: figure fig:invol-garsia-milne {fig=d2-invol-garsia-milne width=0.8}
Chuỗi của nguyên lý đối hợp bắt đầu từ $\{3, 4\}$, với các phần tử của $A$ ở hàng trên và các phần tử của $B$ ở hàng dưới. Các bước $f$ và $f^{-1}$ đi giữa hai hàng, và các phép đối hợp đi dọc theo hàng. Điểm đầu và điểm cuối, được khoanh tròn, là các điểm bất động của $\alpha$ và của $\beta$.
:::

Với ba trong sáu điểm bất động của $\alpha$, ảnh $f(a)$ đã bất động dưới $\beta$, và $\Phi(a) = f(a)$. Với ba điểm còn lại, chuỗi có thêm một vòng, như với $\{3, 4\}$. @exr:invol-gm-table yêu cầu lập toàn bộ bảng.

## Nguyên lý được dùng ở đâu

Ví dụ trên đủ nhỏ để dễ thấy một song ánh trực tiếp. Nguyên lý trở nên quan trọng khi hai tổng có dấu đến từ các đẳng thức của hàm sinh, và các tập điểm bất động là các họ phân hoạch không có ánh xạ nào nhìn thấy được giữa chúng. Garsia và Milne xây dựng nguyên lý để tìm ra chứng minh song ánh đầu tiên của các đẳng thức Rogers-Ramanujan [@garsiamilne1981], mà Chương 5 phát biểu. Song ánh của họ dài, nhưng mọi bước đều tường minh, nên một chương trình có thể chạy nó.

Nguyên lý cho thấy một chứng minh bằng các phép đối hợp đổi dấu luôn chứa một song ánh. Nếu hai tổng các dấu bằng nhau nhờ các song ánh và các phép đối hợp, thì một song ánh giữa các điểm bất động tồn tại và có thể tính được. Đây là một lý do mạnh để ưu tiên các phép đối hợp hơn đại số: đại số chứng minh một đẳng thức của các số, còn các phép đối hợp chứng minh nó bằng các ánh xạ.

::: check chk:invol-garsia-milne
1. Trong ví dụ, hãy tính $\Phi(\{1, 2\})$ và $\Phi(\{2, 4\})$.
2. Trong chứng minh, vì sao cuộc đi không thể kết thúc tại một điểm bất động của $\alpha$ khác với điểm xuất phát của nó?
:::
