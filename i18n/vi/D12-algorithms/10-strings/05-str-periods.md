---
title: "Chu kỳ"
source: content/D12-algorithms/10-strings/05-str-periods.md
source_hash: "4282f770"
translator: agent
reviewed_by: ""
---

## Chu kỳ và biên

Một từ như abcabcab lặp lại với bước 3. Mỗi chữ cái bằng chữ cái ở ba chỗ xa hơn, miễn là chỗ đó nằm trong từ. Bước này là một chu kỳ của từ.

::: definition def:str-period (Chu kỳ)
Cho $w$ là một từ có độ dài $n$, và cho $p \ge 1$. Khi đó $p$ là một **chu kỳ** của $w$ nếu $w_i = w_{i+p}$ với mọi $i$ có $0 \le i < n - p$.
:::

::: lean def:str-period
:::

Mỗi $p \ge n$ là một chu kỳ, vì khi đó điều kiện là rỗng. Từ abcabcab có các chu kỳ 3, 6, 8 và mọi số lớn hơn. Một chu kỳ không nhất thiết chia hết độ dài: abcabcab không phải là một lũy thừa của abc. Chu kỳ là biên nhìn từ phía bên kia.

::: proposition prop:str-period-border (Chu kỳ và biên)
Cho $w$ là một từ có độ dài $n$, và cho $1 \le p \le n$. Khi đó $p$ là một chu kỳ của $w$ khi và chỉ khi $w[p:]$ là một biên của $w$, tức là khi $w$ có một biên độ dài $n - p$. Vậy các chu kỳ của $w$ tới $n$ là các số $n - k$ với $k \in \pi^*(n)$, trong đó $\pi$ là hàm tiền tố của $w$, và chu kỳ nhỏ nhất là $n - \pi(n)$.
:::

::: proof
Điều kiện $w_i = w_{i+p}$ với mọi $i < n - p$ nói rằng $w[0:n-p] = w[p:n]$. Từ này là một hậu tố của $w$, và nó là một tiền tố khi và chỉ khi điều kiện đúng. Nó là thực sự vì $p \ge 1$. Phần còn lại suy ra từ @prop:str-border-chain, mệnh đề liệt kê các độ dài biên của $w = w[0:n]$ là $\pi^*(n)$.
:::

::: lean prop:str-period-border
:::

Hàm Go `Periods` đi xuống theo chuỗi $\pi(n), \pi(\pi(n)), \dots$ và trả về các chu kỳ $n - \pi(n) < n - \pi(\pi(n)) < \dots < n$. Với abcabcab, hàm tiền tố cho $\pi(8) = 5$ và $\pi(5) = 2$ và $\pi(2) = 0$, nên các chu kỳ là 3, 6 và 8. Chu kỳ nhỏ nhất cũng trả lời một câu hỏi về lũy thừa. Một từ $w$ là một lũy thừa $u^k$ với $k \ge 2$ khi và chỉ khi chu kỳ nhỏ nhất $r$ của nó chia hết $n$ và $r < n$ (@exr:str-all-periods).

## Hai chu kỳ

Nếu $w$ có các chu kỳ $p$ và $q$, nó có chu kỳ $\gcd(p, q)$ không? Với các từ dài thì có, và với các từ ngắn thì có thể không. Từ abaaba có độ dài 6 có các chu kỳ 3 và 5 nhưng không có chu kỳ 1. Định lý tiếp theo chỉ ra rằng 6 là độ dài lớn nhất của một từ như vậy.

::: theorem thm:str-fine-wilf (Fine và Wilf)
Cho $w$ là một từ có độ dài $n$ với các chu kỳ $p$ và $q$. Nếu $n \ge p + q - \gcd(p, q)$, thì $\gcd(p, q)$ là một chu kỳ của $w$.
:::

::: lean thm:str-fine-wilf
:::

Kết quả này là **định lý Fine-Wilf**. Chứng minh đi theo thuật toán Euclid. Nó thay cặp $(p, q)$ bằng $(p - q, q)$ và thay từ bằng một từ ngắn hơn, cho tới khi hai chu kỳ bằng nhau.

::: proof
Ta dùng quy nạp theo $p + q$. Nếu $p = q$ thì không có gì để chứng minh. Ngược lại, cho $q < p$, và cho $d = \gcd(p, q)$, cũng là $\gcd(p - q, q)$, như trong một bước của thuật toán Euclid.

Thứ nhất, hậu tố $u = w[q:]$ có các chu kỳ $q$ và $p - q$. Chu kỳ $q$ truyền sang mọi từ con. Với chu kỳ kia, cho $0 \le i < |u| - (p - q) = n - p$. Khi đó $i + q < i + p < n$, và hai chu kỳ của $w$ cho $w_{q+i} = w_i = w_{p+i}$. Vậy $u_i = u_{i+p-q}$. Độ dài của $u$ là $n - q \ge p - d = (p - q) + q - d$. Theo giả thiết quy nạp, $u$ có chu kỳ $d$.

Thứ hai, ta nâng chu kỳ lên $w$. Vì $d$ chia hết $p - q > 0$, ta có $p - q \ge d$, nên $|u| = n - q \ge p - d \ge q$. Với chu kỳ $q$, mọi chữ cái $w_j$ bằng $w_{q+r} = u_r$, trong đó $r = j \bmod q$, vì $q + r < 2q \le n$. Bây giờ cho $j + d < n$, và cho $r$ và $r'$ là số dư của $j$ và $j + d$ modulo $q$. Khi đó $r' - r$ bằng $d$ hoặc $d - q$, trong cả hai trường hợp là một bội của $d$, vì $d$ chia hết $q$. Cả $r$ và $r'$ đều nhỏ hơn $q \le |u|$, và $u$ có chu kỳ $d$. Vậy $w_j = u_r = u_{r'} = w_{j+d}$.
:::

Cận $p + q - \gcd(p, q)$ là chặt. @fig:str-fine-wilf cho thấy lý do bằng một đồ thị trên các vị trí của $w$. Nối $i$ với $i + 3$, và $i$ với $i + 5$, mỗi khi cả hai đều là vị trí. Một từ có các chu kỳ 3 và 5 khi và chỉ khi nó không đổi trên mỗi thành phần liên thông của đồ thị này. Với $n = 6$ có hai thành phần, nên một từ có thể dùng hai chữ cái. Với $n = 7$, đồ thị liên thông, và từ chỉ có một chữ cái. @exr:str-fine-wilf-sharp dựng các ví dụ như vậy với $p = q + 1$.

::: figure fig:str-fine-wilf {fig=d12-str-fine-wilf width=0.9}
Các vị trí của một từ được nối bằng các cung liền cho chu kỳ 3 và bằng các cung nét đứt cho chu kỳ 5. (a) Với $n = 6$, các vị trí 1 và 4, tô màu nhấn, tạo thành một thành phần riêng, và abaaba có cả hai chu kỳ. (b) Với $n = 7$, cung từ 1 tới 6 nối các thành phần lại, nên hai chu kỳ buộc mọi chữ cái bằng nhau.
:::

Định lý nói rằng hai chu kỳ khớp với nhau trong một từ đủ dài thì đến từ một chu kỳ. Nó là một công cụ cơ bản cho các từ có nhiều lặp lại. Hai lần xuất hiện của $p$ trong một văn bản cách nhau một khoảng $d < |p|$ cho $p$ chu kỳ $d$. Cùng với định lý, điều này giới hạn mức độ các lần xuất hiện của một mẫu có thể dồn sát nhau (@exr:str-all-periods).

::: check chk:str-periods
1. Tìm mọi chu kỳ của aabaab và của abaababaab bằng hàm tiền tố.
2. Kiểm tra rằng abaaba có các chu kỳ 3 và 5. Nó thiếu cận nào của định lý, và thiếu bao nhiêu?
3. Một từ có độ dài 10 có các chu kỳ 4 và 6. Nó phải có chu kỳ nào?
:::
