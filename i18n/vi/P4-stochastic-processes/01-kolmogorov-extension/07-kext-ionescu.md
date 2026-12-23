---
title: Định lý Ionescu-Tulcea suy từ định lý Kolmogorov
source: content/P4-stochastic-processes/01-kolmogorov-extension/07-kext-ionescu.md
source_hash: "41a66e2a"
translator: agent
reviewed_by: ""
---

Nhiều dãy được cho từng bước một, mỗi số hạng có một phân phối khi biết các số hạng trước nó. P3 đã phát biểu rằng một quy tắc như vậy xác định một phân phối duy nhất trên các dãy (@thm:mkv-ionescu-tulcea), và đã chứng minh điều đó cho một không gian trạng thái đếm được. Ở đây ta chứng minh nó cho các không gian Ba Lan, bằng định lý mở rộng.

Quy tắc của mỗi bước là một hạch xác suất $P_n$ từ $E^{n+1}$ đến $E$ (@def:cexp-kernel): khi biết quá khứ $x = (x_0, \ldots, x_n)$, số hạng tiếp theo có phân phối $P_n(x, \cdot)$. @fig:kext-ionescu vẽ các bước đầu tiên thành một cây.

::: figure fig:kext-ionescu {fig=p4-kext-ionescu width=1.0 panels=2}
Các hạch của bình Pólya xuất phát từ một bi đỏ và một bi đen, với $1$ chỉ màu đỏ. (a) Cây của ba lần rút đầu tiên, với xác suất của mỗi bước khi biết quá khứ. (b) Xác suất của tám lá: $\frac14$ cho $111$ và $000$, và $\frac{1}{12}$ cho mỗi lá trong sáu lá còn lại.
:::

::: theorem thm:kext-ionescu-tulcea (Định lý Ionescu-Tulcea cho các không gian Ba Lan)
Cho $E$ là một không gian Ba Lan, $\mu$ là một phân phối trên $E$, và với mỗi $n \ge 0$, cho $P_n$ là một hạch xác suất từ $E^{n+1}$ đến $E$. Gọi $X_n$ là các tọa độ của $E^{\mathbb{N}}$, với $\mathbb{N} = \{0, 1, 2, \ldots\}$, và $\mathcal{F}_n = \sigma(X_0, \ldots, X_n)$.

1. Có đúng một xác suất $\mathbb{P}$ trên $(E^{\mathbb{N}}, \mathcal{B}(E)^{\otimes \mathbb{N}})$ sao cho với mọi $n$ và mọi tập Borel $B_0, \ldots, B_n$,
$$ \mathbb{P}(X_0 \in B_0, \ldots, X_n \in B_n) = \int_{B_0} \mu(dx_0) \int_{B_1} P_0(x_0, dx_1) \cdots \int_{B_n} P_{n-1}(x_0, \ldots, x_{n-1}, dx_n) . $$ {#eq:kext-it-fdd}
2. Dưới $\mathbb{P}$, phân phối của $X_0$ là $\mu$, và $\mathbb{P}(X_{n+1} \in B \mid \mathcal{F}_n) = P_n(X_0, \ldots, X_n, B)$ hầu chắc chắn, với mỗi $n$ và mỗi tập Borel $B$.
3. Nếu $P_n(x_0, \ldots, x_n, \cdot) = P(x_n, \cdot)$ với một hạch Markov $P$ trên $E$ thì $\mathbb{P}$ là phân phối $\mathbb{P}_\mu$ của xích chính tắc (@def:mkv-canonical), và $(X_n)$ là một xích Markov với hạch $P$ và phân phối ban đầu $\mu$.
:::

::: proof
*Bước 1: các phân phối của các số hạng đầu tiên.* Đặt $\lambda_0 = \mu$ trên $E$. Cho trước một xác suất $\lambda_n$ trên $E^{n+1}$, đặt
$$ \lambda_{n+1}(C) = \int_{E^{n+1}} P_n(x, C_x) \, \lambda_n(dx) , \qquad C_x = \{ y \in E : (x, y) \in C \} , $$ {#eq:kext-it-step}
với $C \in \mathcal{B}(E^{n+2})$. Ánh xạ $x \mapsto P_n(x, C_x)$ là đo được. Thật vậy, với $C = A \times B$ nó là $\mathbf{1}_A(x) P_n(x, B)$. Nhờ tính cộng tính và tính liên tục của mỗi $P_n(x, \cdot)$, các tập $C$ làm cho nó đo được tạo thành một hệ Dynkin. Vậy theo định lý π-λ (@thm:salg-pi-lambda), nó đo được với mọi $C$. Theo định lý hội tụ đơn điệu, $\lambda_{n+1}$ là một xác suất. Nhờ các hàm đơn giản và hội tụ đơn điệu, với mỗi hàm đo được $g \ge 0$ trên $E^{n+2}$, ánh xạ $x \mapsto \int_E g(x, y) \, P_n(x, dy)$ là đo được, và $\int g \, d\lambda_{n+1} = \int_{E^{n+1}} \int_E g(x, y) \, P_n(x, dy) \, \lambda_n(dx)$. Với các hộp, @eq:kext-it-step cho vế phải của @eq:kext-it-fdd với $n + 1$ thay cho $n$.

*Bước 2: tính tương thích.* Vì $P_n(x, E) = 1$, ta có $\lambda_{n+1}(C \times E) = \lambda_n(C)$. Với một tập hữu hạn $J \subseteq \mathbb{N}$ và $n \ge \max J$, gọi $\nu_J$ là ảnh của $\lambda_n$ qua phép thu hẹp từ $\{0, \ldots, n\}$ xuống $J$. Theo đẳng thức vừa rồi, nó không phụ thuộc vào $n$, và họ $(\nu_J)$ là xạ ảnh theo @eq:kext-proj-compose. Theo @thm:kext-extension, có một xác suất $\mathbb{P}$ trên $E^{\mathbb{N}}$ với các ảnh $\nu_J$, và nó thỏa mãn @eq:kext-it-fdd. Các hộp trên $\{0, \ldots, n\}$ tạo thành một π-hệ sinh ra σ-đại số tích, nên $\mathbb{P}$ là duy nhất theo @thm:pspace-law-unique.

*Bước 3: phân phối có điều kiện.* Theo cách dựng, $(X_0, \ldots, X_n)$ có phân phối $\lambda_n$. Mỗi $A' \in \mathcal{F}_n$ có dạng $\{(X_0, \ldots, X_n) \in A\}$ với một tập Borel $A \subseteq E^{n+1}$. Theo @eq:kext-it-step với $C = A \times B$,
$$ \mathbb{P}(A' \cap \{X_{n+1} \in B\}) = \int_A P_n(x, B) \, \lambda_n(dx) = \mathbb{E}\big[\mathbf{1}_{A'} \, P_n(X_0, \ldots, X_n, B)\big] . $$
Đây là phần 2.

*Bước 4: các xích.* Với $P_n(x, \cdot) = P(x_n, \cdot)$, @eq:kext-it-fdd chính là @eq:mkv-fdd, và phần 2 cho @eq:mkv-chain.
:::

::: lean thm:kext-ionescu-tulcea
:::

Ionescu-Tulcea chứng minh định lý mà không cần điều kiện nào trên $E$ [@ionescutulcea1949], bằng cách lấy tích phân theo từng tọa độ một thay cho các tập compact. P3 đã phát biểu dạng tổng quát này. Trường hợp Ba Lan bao gồm các tập đếm được của Chương 2, đường thẳng thực và $\mathbb{R}^d$. Ngược lại, với $S = \mathbb{R}$ và $T = \mathbb{N}$, định lý này cho định lý mở rộng, vì theo @thm:cexp-regular-exists mỗi $\lambda_{n+1}$ tách thành $\lambda_n$ và một hạch $P_n$ (@exr:kext-extension-from-it). Sự tách này đúng trên mọi không gian Ba Lan, nhưng P3 không chứng minh điều đó.

::: example ex:kext-polya-kernels (Bình Pólya qua các hạch)
Rút bi từ một bình có một bi đỏ và một bi đen, và trả mỗi bi lại cùng với một bi nữa cùng màu. Với $1$ chỉ màu đỏ, lần rút đầu tiên có phân phối $\mu = (\frac12, \frac12)$. Sau các lần rút $x_0, \ldots, x_n$, bình chứa $n + 3$ bi, và $1 + x_0 + \cdots + x_n$ bi trong số đó màu đỏ. Vậy
$$ P_n(x_0, \ldots, x_n, \{1\}) = \frac{1 + x_0 + \cdots + x_n}{n + 3} . $$
Hạch này dùng toàn bộ quá khứ, chứ không chỉ lần rút cuối. Theo @thm:kext-ionescu-tulcea, các lần rút tạo thành một dãy ngẫu nhiên. Cây của @fig:kext-ionescu gán cho dãy $110$ xác suất $\frac12 \cdot \frac23 \cdot \frac14 = \frac{1}{12}$, và $101$ và $011$ cũng nhận cùng giá trị đó. Hàm Go `PolyaSequenceProb` tính các tích này.
:::

::: check chk:kext-ionescu
1. Hãy viết @eq:kext-it-fdd với $n = 1$, với hạch $P_0(x, \cdot) = \mathcal{N}(x, 1)$ và $\mu = \mathcal{N}(0, 1)$, và tìm phân phối của $(X_0, X_1)$.
2. Trong bình Pólya, hãy tìm $\mathbb{P}(X_0 = 1, X_1 = 1, X_2 = 1, X_3 = 1)$.
3. Chứng minh dùng việc $E$ là không gian Ba Lan ở đâu?
:::
