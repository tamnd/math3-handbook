---
title: Điều kiện hạng Kalman
source: content/C24-control-theory/02-controllability/03-ctrb-kalman.md
source_hash: "aac29710"
translator: agent
reviewed_by: ""
---

Xét hệ chéo $x_1' = x_1 + u$, $x_2' = 2 x_2 + u$ với một đầu vào. Ở đây $B = (1, 1)^{\mathsf T}$ và $AB = (1, 2)^{\mathsf T}$, và hai cột này độc lập. Theo @thm:ctrb-image, không gian tới được là $\mathbb{R}^2$ với mọi thời gian. Nếu tốc độ tăng thứ hai cũng bằng $1$, thì hai tọa độ tuân theo cùng một phương trình, $x_1 - x_2$ thỏa $(x_1 - x_2)' = x_1 - x_2$, và điều khiển không thể thay đổi hiệu này. Hạng của $\mathcal{C}(A, B)$ nhận ra sự khác biệt đó, và mục này biến nó thành một tiêu chuẩn.

## Định lý

::: theorem thm:ctrb-kalman (Điều kiện hạng Kalman) {lean="none: chưa có kế hoạch gắn với Lean"}
Với một cặp $(A, B)$, năm mệnh đề sau là tương đương.

(a) Cặp $(A, B)$ điều khiển được.

(b) Có một $T > 0$ sao cho $W_T$ khả nghịch.

(c) Với mọi $T > 0$, ma trận $W_T$ khả nghịch.

(d) $\operatorname{rank} \mathcal{C}(A, B) = \operatorname{rank} [B, AB, \dots, A^{n-1} B] = n$.

(e) Với mọi $T > 0$ và với hai trạng thái bất kỳ $x^0$ và $x^1$, có một điều khiển chấp nhận được đưa $x^0$ tới $x^1$ trong thời gian $T$.
:::

::: proof
Theo @thm:ctrb-image, $\operatorname{im} W_T = \operatorname{im} \mathcal{C}(A, B)$ với mọi $T > 0$. Một ma trận vuông khả nghịch khi và chỉ khi ảnh của nó là $\mathbb{R}^n$. Vậy mỗi mệnh đề (b) và (c) tương đương với $\operatorname{im} \mathcal{C}(A, B) = \mathbb{R}^n$, tức là (d).

Nếu (d) đúng, thì @thm:ctrb-image cho $R_T(x^0) = e^{AT} x^0 + \mathbb{R}^n = \mathbb{R}^n$ với mọi $T > 0$ và mọi $x^0$. Đây là (e). Mệnh đề (e) kéo theo (a), với một $T$ bất kỳ.

Nếu (a) đúng, thì mỗi $x^1$ được đưa tới từ $0$ trong một thời gian $T > 0$ nào đó, và thời gian này có thể phụ thuộc vào $x^1$. Vậy $x^1 \in R_T(0) = \operatorname{im} \mathcal{C}(A, B)$, và không gian này không phụ thuộc vào $T$. Do đó $\operatorname{im} \mathcal{C}(A, B) = \mathbb{R}^n$, tức là (d).
:::

Mệnh đề (d) là **điều kiện hạng Kalman**. Nó chỉ đòi hỏi một phép tính hữu hạn với các phần tử của $A$ và $B$. Với các phần tử hữu tỉ, ta có thể tính hạng một cách chính xác, chẳng hạn bằng phép rút gọn hàng trên $\mathbb{Q}$. Mệnh đề (e) nói rằng một hệ tuyến tính điều khiển được, khi không có cận cho $u$, có thể thực hiện mọi phép di chuyển trong mọi thời gian, dù ngắn tới đâu. Điều khiển của @thm:ctrb-energy thực hiện phép di chuyển đó bằng một điều khiển liên tục.

## Đổi tọa độ

Cho $S$ là một ma trận khả nghịch cỡ $n \times n$ và đặt $x = Sz$. Khi đó $z' = S^{-1} A S z + S^{-1} B u$, một cặp mới $(\tilde A, \tilde B) = (S^{-1} A S, S^{-1} B)$. Vì $\tilde A^k \tilde B = S^{-1} A^k S S^{-1} B = S^{-1} A^k B$,
$$ \mathcal{C}(\tilde A, \tilde B) = S^{-1} \mathcal{C}(A, B) , \qquad \operatorname{rank} \mathcal{C}(\tilde A, \tilde B) = \operatorname{rank} \mathcal{C}(A, B) . $$ {#eq:ctrb-coordinates}
Vậy tính điều khiển được không phụ thuộc vào tọa độ, và không gian tới được đổi theo tọa độ: $\operatorname{im} \mathcal{C}(\tilde A, \tilde B) = S^{-1} \operatorname{im} \mathcal{C}(A, B)$.

::: example ex:ctrb-tanks (Ba bể thành một hàng)
Ba bể giống nhau đứng thành một hàng, và các ống nối bể thứ nhất với bể thứ hai và bể thứ hai với bể thứ ba. Lưu lượng trong một ống tỉ lệ với hiệu của các mực nước. Với các mực nước $x_1, x_2, x_3$ và một lưu lượng vào $u$,
$$ A = \begin{bmatrix} -1 & 1 & 0 \\ 1 & -2 & 1 \\ 0 & 1 & -1 \end{bmatrix} . $$
Lưu lượng vào bể thứ nhất cho $b = e_1$, $Ab = (-1, 1, 0)^{\mathsf T}$ và $A^2 b = (2, -3, 1)^{\mathsf T}$. Ma trận $\mathcal{C}(A, b)$ là tam giác trên với đường chéo $1, 1, 1$, nên định thức của nó là $1$, và cặp này điều khiển được.

Lưu lượng vào bể ở giữa cho $b = e_2$, $Ab = (1, -2, 1)^{\mathsf T}$ và $A^2 b = (-3, 6, -3)^{\mathsf T} = -3 Ab$. Hạng là $2$, và không gian tới được là bao tuyến tính của $e_2$ và $e_1 + e_3$, tức là mặt phẳng $x_1 = x_3$. Lý do là tính đối xứng: $(x_1 - x_3)' = -(x_1 - x_3)$ với mọi điều khiển. Hiệu mực nước của hai bể ngoài giảm dần, nhưng không lưu lượng vào nào ở bể giữa có thể thay đổi hiệu này.
:::

## Thời gian rời rạc

Trong thời gian rời rạc, hệ là $x_{k+1} = A x_k + B u_k$ với $u_k \in \mathbb{R}^m$, và phép quy nạp cho
$$ x_N = A^N x_0 + \sum_{j=0}^{N-1} A^{N-1-j} B u_j , \qquad \text{nên} \qquad x_N \in A^N x_0 + K_N , $$ {#eq:ctrb-discrete}
trong đó $K_N = \operatorname{im} [B, AB, \dots, A^{N-1} B]$, và mỗi điểm của $A^N x_0 + K_N$ là một giá trị của $x_N$. Các không gian $K_N$ lớn dần theo $N$, và $K_N = K_n = \operatorname{im} \mathcal{C}(A, B)$ với $N \ge n$ theo @thm:minp-cayley-hamilton. Ở đây ba khái niệm khác nhau, vì $A^N$ không nhất thiết khả nghịch.

::: proposition prop:ctrb-discrete (Ba khái niệm trong thời gian rời rạc) {lean="none: chưa có kế hoạch gắn với Lean"}
Cho $V = \operatorname{im} \mathcal{C}(A, B)$.

1. Ba mệnh đề sau là tương đương: mỗi trạng thái tới được từ $0$ sau một số bước nào đó; mỗi trạng thái được đưa tới mỗi trạng thái trong $n$ bước; $\operatorname{rank} \mathcal{C}(A, B) = n$.
2. Mỗi trạng thái có thể được đưa về $0$ sau một số bước nào đó khi và chỉ khi $\operatorname{im} A^n \subseteq V$. Khi đó $n$ bước là đủ cho mọi trạng thái.
3. Nếu $A$ khả nghịch, thì các mệnh đề của phần 1 và phần 2 đều tương đương với nhau.
:::

::: proof
Phần 1. Nếu mỗi trạng thái tới được từ $0$, thì $\mathbb{R}^n = \bigcup_N K_N = V$, vì mọi $K_N$ đều nằm trong $V$. Nếu $V = \mathbb{R}^n$, thì $A^n x_0 + K_n = \mathbb{R}^n$ theo @eq:ctrb-discrete, nên mỗi trạng thái đi tới mỗi trạng thái trong $n$ bước. Điều này chứa mệnh đề thứ nhất.

Phần 2. Theo @eq:ctrb-discrete, mọi trạng thái đi về $0$ trong $N$ bước khi và chỉ khi $\operatorname{im} A^N \subseteq K_N$. Vậy điều kiện $\operatorname{im} A^n \subseteq V = K_n$ là đủ, với $n$ bước. Ngược lại, giả sử mỗi trạng thái đi về $0$ sau một số bước nào đó, và số bước này có thể phụ thuộc vào trạng thái. Nếu $x_0$ đi về $0$ trong $N_0$ bước, thì điều khiển $0$ sau đó giữ nó tại $0$, nên nó đi về $0$ trong mọi số bước $N \ge N_0$. Cho $N$ là số lớn nhất trong các số này đối với các vectơ của một cơ sở. Theo @eq:ctrb-discrete, một tổ hợp của các điều khiển cho các vectơ cơ sở đưa cùng tổ hợp đó của các điểm xuất phát về $0$, nên mỗi trạng thái đi về $0$ trong $N$ bước. Do đó $\operatorname{im} A^N \subseteq K_N \subseteq V$. Đặt $E_k = V + \operatorname{im} A^k$. Vì $AV \subseteq V$ theo @thm:minp-cayley-hamilton, ta có $A E_k \subseteq E_{k+1}$ và $E_{k+1} = V + A E_k$. Các không gian $E_k$ nhỏ dần, bắt đầu từ $E_0 = \mathbb{R}^n$. Nếu $E_k = E_{k+1}$ với một $k$ nào đó, thì $E_{k+2} = V + A E_{k+1} = V + A E_k = E_{k+1}$, và dãy không đổi từ $k$ trở đi. Vậy dãy giảm thực sự nhiều nhất $n - \dim V$ lần, và $E_k = E_n$ với mọi $k \ge n$. Ta có $E_N = V$, nên $E_n = E_{\max(n, N)} = V$, và $\operatorname{im} A^n \subseteq V$.

Phần 3. Phần 1 cho $V = \mathbb{R}^n$, và khi đó $\operatorname{im} A^n \subseteq V$. Nếu $A$ khả nghịch và $\operatorname{im} A^n \subseteq V$, thì $V \supseteq \operatorname{im} A^n = \mathbb{R}^n$.
:::

Sự khác biệt trong phần 2 là có thật. Lấy $n = 1$, $A = 0$ và $B = 0$. Khi đó $x_1 = 0$ với mọi điểm xuất phát, nên mỗi trạng thái đi về $0$ trong một bước, nhưng không có trạng thái nào khác $0$ từng tới được. Với $n = 2$, $A = \begin{bmatrix} 0 & 1 \\ 0 & 0 \end{bmatrix}$ và $B = e_1$, ta có $A^2 = 0$, nên mỗi trạng thái tới $0$ sau hai bước với $u = 0$, nhưng $AB = 0$ và $V$ là trục $x_1$. Nói chung không thể giảm số bước $n$: với cùng $A$ và $B = e_2$, một bước chỉ tới được $K_1 = \operatorname{span}(e_2)$, và hai bước tới được $\mathbb{R}^2$.

Trong thời gian liên tục, ba khái niệm trùng nhau, với mọi cặp. Theo @thm:ctrb-image, $0 \in R_T(x^0)$ có nghĩa là $-e^{AT} x^0 \in V$. Không gian $V$ bất biến dưới $A$, nên nó bất biến dưới mọi lũy thừa của $A$ và dưới $e^{-AT} = \sum_k (-T)^k A^k / k!$. Ma trận $e^{AT}$ khả nghịch theo @prop:jor-det-exp, với nghịch đảo $e^{-AT}$. Vậy $-e^{AT} x^0 \in V$ khi và chỉ khi $x^0 \in V$, với mọi $T > 0$. Do đó mỗi trạng thái có thể được đưa về $0$, trong một thời gian có thể phụ thuộc vào nó, khi và chỉ khi $V = \mathbb{R}^n$.

::: check chk:ctrb-kalman
1. Tính hạng của $\mathcal{C}(A, B)$ với $A = \begin{bmatrix} 0 & 1 \\ -1 & 0 \end{bmatrix}$ và $B = e_1$, và với $A = I_2$ và $B = e_1$.
2. Trong @ex:ctrb-tanks với lưu lượng vào ở bể giữa, bắt đầu tại $x = (1, 0, 0)$. Hệ có thể tới được những trạng thái nào tại thời điểm $T = 1$?
3. Tìm một cặp rời rạc với $n = 2$ và $A^2 \ne 0$ sao cho mỗi trạng thái đi về $0$ trong hai bước nhưng $(A, B)$ không điều khiển được.
:::
