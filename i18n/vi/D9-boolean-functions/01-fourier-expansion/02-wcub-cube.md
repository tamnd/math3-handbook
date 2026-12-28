---
title: "Hình lập phương và các hàm trên đó"
source: content/D9-boolean-functions/01-fourier-expansion/02-wcub-cube.md
source_hash: "c2d65559"
translator: agent
reviewed_by: ""
---

Mọi hàm trong cuốn sách này đều xác định trên một không gian, đó là tập các vectơ dấu với xác suất đều. Mục này cố định không gian đó, cách gọi để đổi bit thành dấu, và tích trong mà phần còn lại của chương dùng.

::: definition def:wcub-cube (Hình lập phương Boole) {lean="none: planned for Math3/D9/Ch01Fourier.lean, which is not written yet"}
Cho $n \ge 1$. **Hình lập phương Boole** là tập $\{-1, 1\}^n$ gồm các vectơ $x = (x_1, \dots, x_n)$ với mỗi $x_i \in \{-1, 1\}$, cùng với xác suất đều: mỗi điểm trong $2^n$ điểm của nó có xác suất $2^{-n}$.
:::

Ta cũng cho phép $n = 0$. Khi đó hình lập phương có một điểm, là vectơ rỗng.

Hình lập phương Boole là một [[finite-probability-space|không gian xác suất hữu hạn]] (@def:finite-probability-space) trong đó các điểm có xác suất bằng nhau. Khi $x$ là một điểm ngẫu nhiên đều, các tọa độ $x_1, \dots, x_n$ của nó độc lập, và mỗi tọa độ bằng $1$ hoặc $-1$ với xác suất $\frac{1}{2}$. Ta viết $[n] = \{1, \dots, n\}$. Với một hàm $f \colon \{-1, 1\}^n \to \mathbb{R}$, [[expectation|kỳ vọng]] là trung bình các giá trị của nó:

$$ \mathbb{E}[f] = \mathbb{E}_x[f(x)] = \frac{1}{2^n} \sum_{x \in \{-1, 1\}^n} f(x) . $$ {#eq:wcub-mean}

Một hàm $f$ trên hình lập phương là *hàm Boole* nếu mỗi giá trị $f(x)$ là $-1$ hoặc $1$. Khi nào cuốn sách này muốn nói đến các giá trị trong $\{0, 1\}$, nó sẽ nói rõ. Với một tập $A$ các điểm, $1_A$ là hàm bằng $1$ trên $A$ và bằng $0$ ở ngoài, và $\mu(A) = \mathbb{E}[1_A] = |A| / 2^n$ là độ đo của $A$.

Với hai điểm $x$ và $y$, điểm $xy$ là tích theo từng tọa độ, $(xy)_i = x_i y_i$. Với phép nhân này, hình lập phương là một nhóm: điểm $(1, \dots, 1)$ là phần tử đơn vị, và mỗi điểm là nghịch đảo của chính nó, vì $x_i^2 = 1$. Với $i \in [n]$, điểm $x^{\oplus i}$ là $x$ với dấu của $x_i$ đã đổi, và $x^{i \to b}$ là $x$ với $x_i$ được thay bằng $b \in \{-1, 1\}$. Hai điểm $x$ và $x^{\oplus i}$ kề nhau trong [[hypercube-graph|đồ thị siêu lập phương]] $Q_n$ (@def:graph-hypercube), khi ta viết mỗi điểm thành một từ nhị phân theo quy tắc của đoạn tiếp theo.

## Dấu, bit và giá trị chân lý

Một bit $b \in \{0, 1\}$ trở thành dấu $(-1)^b$. Vậy bit $0$ là dấu $1$, và bit $1$ là dấu $-1$. Phép cộng các bit modulo 2 trở thành phép nhân các dấu, vì $(-1)^{b + c} = (-1)^b (-1)^c$. Ta đọc bit $1$ là “đúng” và bit $0$ là “sai”. Sau đây là bảng chuyển đổi.

| bit | dấu | giá trị chân lý |
| --- | --- | --- |
| $0$ | $1$ | sai |
| $1$ | $-1$ | đúng |

Với cách nói này, hàm $\mathrm{AND}_n$ chỉ bằng $-1$ tại điểm $(-1, \dots, -1)$, nơi mọi đầu vào đều đúng. Hàm $\mathrm{OR}_n$ chỉ bằng $1$ tại điểm $(1, \dots, 1)$. Hàm đa số $\mathrm{Maj}_n$, với $n$ lẻ, là dấu của $x_1 + \dots + x_n$. Nó bằng $-1$ khi hơn một nửa số đầu vào là đúng.

Ánh xạ từ bit sang dấu đảo ngược thứ tự: bit $0$ nhỏ hơn bit $1$, nhưng dấu $1$ lớn hơn dấu $-1$. Ta nói $f$ *tăng* nếu $f(x) \le f(y)$ mỗi khi $x_i \le y_i$ với mọi $i$. Ánh xạ này đảo ngược thứ tự của các đầu vào và cả thứ tự của các giá trị. Vậy một hàm tăng theo các bit thì cũng tăng theo các dấu.

::: example ex:wcub-and-order (AND trong hai cách mã hóa)
Theo các bit, $\mathrm{AND}_2(a_1, a_2) = a_1 a_2$, và hàm này tăng: nó chỉ bằng $1$ tại $(1, 1)$, điểm lớn nhất. Theo các dấu, $\mathrm{AND}_2$ chỉ bằng $-1$ tại $(-1, -1)$, điểm nhỏ nhất, và bằng $1$ tại ba điểm còn lại. Vậy nó cũng tăng theo các dấu.
:::

## Không gian các hàm

Các hàm $f \colon \{-1, 1\}^n \to \mathbb{R}$ tạo thành một [[vector-space|không gian vectơ]] thực với các phép toán trên giá trị. $2^n$ hàm $1_{\{a\}}$, mỗi hàm ứng với một điểm $a$, là một cơ sở, vì $f = \sum_a f(a) 1_{\{a\}}$ và tổng này là cách duy nhất để viết $f$ qua chúng. Vậy không gian này có [[dimension|số chiều]] $2^n$.

Trên không gian này ta dùng [[inner-product|tích trong]] và các chuẩn của độ đo xác suất, không phải của độ đo đếm. Với $1 \le p < \infty$,

$$ \langle f, g \rangle = \mathbb{E}[f g] , \qquad \lVert f \rVert_p = \mathbb{E}\big[ |f|^p \big]^{1/p} , \qquad \lVert f \rVert_\infty = \max_x |f(x)| . $$ {#eq:wcub-inner}

Vậy $\lVert f \rVert_2^2 = \langle f, f \rangle$, và $\lVert 1 \rVert_p = 1$ với mỗi $p$. Một hàm Boole có $|f| = 1$ tại mỗi điểm, nên $\lVert f \rVert_p = 1$ với mọi $p$. Tích trong này xác định dương: $\langle f, f \rangle = 0$ buộc $f(x) = 0$ tại mỗi điểm, vì mỗi điểm có xác suất dương.

Với các hàm Boole, tích trong đếm các điểm mà tại đó hai hàm bằng nhau.

::: proposition prop:wcub-distance (Tích trong và sự khác nhau) {lean="none: planned for Math3/D9/Ch01Fourier.lean, which is not written yet"}
Cho $f, g \colon \{-1, 1\}^n \to \{-1, 1\}$. Khi đó $\langle f, g \rangle = 1 - 2 \Pr_x[f(x) \ne g(x)]$.
:::

::: proof
Tại một điểm có $f(x) = g(x)$ ta có $f(x) g(x) = 1$, và tại một điểm có $f(x) \ne g(x)$ ta có $f(x) g(x) = -1$. Đặt $q = \Pr_x[f(x) \ne g(x)]$. Khi đó $\mathbb{E}[f g] = (1 - q) \cdot 1 + q \cdot (-1) = 1 - 2q$.
:::

Vậy $\langle f, g \rangle = 1$ khi $f = g$, và $\langle f, g \rangle = -1$ khi $g = -f$. Hai hàm Boole trực giao khi chúng bằng nhau tại đúng một nửa số điểm.

::: example ex:wcub-dictator-majority (Một người bỏ phiếu và kết quả)
Cho $f(x) = x_1$ và $g = \mathrm{Maj}_3$. Người bỏ phiếu thứ nhất thua khi hai người kia đồng ý với nhau nhưng không đồng ý với $x_1$. Đó là các điểm $(1, -1, -1)$ và $(-1, 1, 1)$, hai trong tám điểm. Vậy $\Pr[x_1 \ne \mathrm{Maj}_3(x)] = \frac{1}{4}$, và $\langle x_1, \mathrm{Maj}_3 \rangle = 1 - \frac{2}{4} = \frac{1}{2}$. Đây là hệ số của $x_1$ trong đa thức của @sec:wcub-opening, và @sec:wcub-expansion cho thấy rằng đây không phải là sự ngẫu nhiên.
:::

::: pitfall pit:wcub-two-codes (Hai cách mã hóa giá trị đúng)
Nhiều sách viết “đúng” là $1$ và “sai” là $-1$, hoặc dùng các giá trị $0$ và $1$. Các công thức của cuốn sách này dùng $-1$ cho “đúng”, để “đúng” là bit $1$. Khi so sánh với một cuốn sách khác, trước hết hãy đổi cách viết. Nếu bạn đổi chỗ hai dấu, thì chỉ có dấu của các hệ số trong @sec:wcub-expansion thay đổi. Các giá trị $0$ và $1$ thì làm thay đổi cả độ lớn của chúng.
:::

::: check chk:wcub-cube

1. Tính $\mathbb{E}[\mathrm{OR}_3]$ và $\Pr[\mathrm{OR}_3(x) = -1]$.
2. Cho $f = \mathrm{AND}_2$ và $g = \mathrm{OR}_2$ trên hai bit. Tìm $\langle f, g \rangle$ theo hai cách: từ các giá trị, và từ @prop:wcub-distance.
3. Hàm chẵn lẻ $x_1 x_2$ có tăng theo các dấu không? Nó có tăng theo các bit không?
:::
