---
title: "Lưỡng phân Jategaonkar"
source: content/A18-noncommutative-rings/02-rings-of-fractions/05-oreq-jategaonkar.md
source_hash: "4b6bbd63"
translator: agent
reviewed_by: ""
---

Đại số tự do $k\langle a, b \rangle$ là ví dụ đầu tiên về một miền không phải là Ore (@sec:oreq-opening). Năm 1969, Jategaonkar chỉ ra rằng trên một trường, đây là vật cản duy nhất [@jategaonkar1969]: một miền không phải là Ore thì chứa một bản sao của đại số tự do.

Trong mục này, $k$ là một trường và $R$ là một $k$-đại số đồng thời là một miền. Vậy $k$ nằm trong tâm của $R$: $c r = r c$ với $c \in k$ và $r \in R$. Với $a, b \in R$, tính chất phổ dụng của đại số tự do (@thm:talg-universal) cho đúng một đồng cấu $k$-đại số $k\langle x, y \rangle \to R$ với $x \mapsto a$ và $y \mapsto b$. Ta viết $f(a, b)$ cho ảnh của $f$. Ánh xạ này thay mỗi từ theo $x$ và $y$ bằng tích tương ứng của $a$ và $b$. Ta nói $a$ và $b$ sinh ra một đại số tự do nếu ánh xạ này là đơn ánh. Bậc của một $f$ khác không là độ dài lớn nhất của một từ trong $f$ có hệ số khác không.

::: theorem thm:oreq-jategaonkar (Lưỡng phân Jategaonkar) {lean="none: Mathlib has no statement on free subalgebras of a domain; the plan marks it new for math3-lean"}
Cho $k$ là một trường và $R$ là một $k$-đại số đồng thời là một miền. Cho $a, b \in R$ khác không.

1. Nếu $R a \cap R b = 0$, thì $a$ và $b$ sinh ra một đại số tự do.
2. Nếu $a R \cap b R = 0$, thì $a$ và $b$ sinh ra một đại số tự do.

Do đó, nếu không có hai phần tử nào của $R$ sinh ra một đại số tự do, thì $R$ là một miền Ore trái và phải.
:::

::: proof
Kế hoạch: với phần 1, lấy một $f$ khác không có bậc nhỏ nhất sao cho $f(a, b) = 0$, và tách số hạng tự do của nó ra, $f = c + g x + h y$. Nếu $f$ là hằng, nó không thể bằng không trong $R$. Nếu $c = 0$, điều kiện $R a \cap R b = 0$ tách $f(a, b)$ thành hai quan hệ ngắn hơn. Nếu $c \neq 0$, nhân bên trái với $b$ và dùng việc $c$ thuộc tâm: khi đó $b$ khả nghịch. Phần 2 là phần 1 trong vành đối.

1. Giả sử $f(a, b) = 0$ với một $f$ khác không nào đó. Chọn một $f$ như vậy có bậc nhỏ nhất. Mỗi từ có độ dài dương đều tận cùng bằng $x$ hoặc bằng $y$. Vậy $f = c + g x + h y$ với $c \in k$ và $g, h \in k\langle x, y \rangle$, và khi $g$ và $h$ khác không thì bậc của chúng nhỏ hơn bậc của $f$. Từ đây, viết $g = g(a, b)$ và $h = h(a, b)$ trong $R$. Khi đó
$$ c + g a + h b = 0 . $$ {#eq:oreq-relation-split}

Trường hợp 1: $f$ là hằng, nên $f = c \neq 0$. Khi đó $c \cdot 1 = 0$ trong $R$. Nhân với $c^{-1} \in k$: ta được $1 = 0$ trong $R$, điều này sai.

Trường hợp 2: $c = 0$. Khi đó $g a = - h b$ thuộc $R a \cap R b = 0$. Vì $a \neq 0$, $b \neq 0$ và $R$ là một miền, $g(a, b) = 0$ và $h(a, b) = 0$. Vì $f \neq 0$, một trong hai đa thức $g$ và $h$ khác không, và bậc của nó nhỏ hơn bậc của $f$. Điều này mâu thuẫn với cách chọn $f$.

Trường hợp 3: $c \neq 0$ và $f$ không phải là hằng. Nhân bên trái @eq:oreq-relation-split với $b$. Ở đây ta dùng việc $c$ thuộc tâm: $b c = c b$. Ta được
$$ (b g) a = - (c + b h) b \in R a \cap R b = 0 . $$
Vậy $b g a = 0$, và $g = 0$ trong $R$, vì $R$ là một miền và $a, b \neq 0$. Bây giờ @eq:oreq-relation-split nói rằng $h b = - c$. Vậy $(- c^{-1} h) b = 1$, và $R b$ chứa $1$. Khi đó $R b = R$, và $R a \cap R b = R a$ chứa $a \neq 0$, mâu thuẫn với giả thiết. Trường hợp này không cần đến cách chọn bậc nhỏ nhất.

Vậy không có $f$ khác không nào có $f(a, b) = 0$, và $a$ và $b$ sinh ra một đại số tự do.

2. Cho $R^{\mathrm{op}}$ là vành đối, với phép nhân $r * u = u r$ (@def:lmod-opposite-ring). Nó cũng là một $k$-đại số và là một miền. Trong $R^{\mathrm{op}}$, các bội trái của $a$ là các phần tử $r * a = a r$, nên $a R \cap b R = 0$ có nghĩa là $R^{\mathrm{op}} * a \cap R^{\mathrm{op}} * b = 0$. Theo phần 1, $a$ và $b$ sinh ra một đại số tự do trong $R^{\mathrm{op}}$. Một từ $x_1 x_2 \cdots x_n$ theo $x$ và $y$ được biến thành $a_1 * a_2 * \cdots * a_n = a_n \cdots a_2 a_1$, tức là ảnh trong $R$ của từ viết theo thứ tự ngược lại. Phép đảo ngược từ là một song ánh trên cơ sở gồm các từ, nên nó là một song ánh tuyến tính $f \mapsto \bar{f}$ của $k\langle x, y \rangle$. Nếu $f(a, b) = 0$ trong $R$, thì $\bar{f}$ được biến thành $0$ trong $R^{\mathrm{op}}$, nên $\bar{f} = 0$ và $f = 0$.

Về câu cuối cùng: nếu $R$ không phải là Ore trái, thì $R a \cap R b = 0$ với $a, b$ khác không nào đó, và phần 1 cho một đại số tự do. Nếu $R$ không phải là Ore phải, phần 2 cho một đại số tự do.
:::

Hãy chú ý các phía: phần 1 xuất phát từ việc điều kiện Ore trái không đúng, còn phần 2 xuất phát từ việc điều kiện Ore phải không đúng. @sec:oreq-free-embeds cần phần 2. @fig:oreq-dichotomy vẽ hai trường hợp này.

::: figure fig:oreq-dichotomy {fig=a18-oreq-dichotomy width=0.9}
Hai trường hợp đối với một miền $R$ trên một trường $k$. Trong trường hợp thứ nhất, hai phần tử khác không bất kỳ có một bội chung trái khác không, và $R$ có một vành chia các thương trái. Trong trường hợp thứ hai, có hai phần tử $a, b$ không có bội chung như vậy, và khi đó chúng sinh ra một đại số tự do.
:::

Chứng minh dùng việc $k$ là một trường trong các Trường hợp 1 và 3, ở đó ta chia cho $c$, và dùng việc $k$ thuộc tâm trong Trường hợp 3. Chiều ngược lại của định lý không đúng: một đại số tự do nằm trong $R$ không ngăn $R$ là Ore. Một vành chia là Ore, và @thm:oreq-free-embeds đặt một đại số tự do vào bên trong một vành chia.

::: example ex:oreq-free-inside-free (Các đại số tự do bên trong đại số tự do)
Trong $R = k\langle a, b \rangle$, mọi phần tử của $R a^2$ là một tổ hợp của các từ tận cùng bằng $a^2$, và mọi phần tử của $R b$ là một tổ hợp của các từ tận cùng bằng $b$. Vậy $R a^2 \cap R b = 0$, và theo phần 1, các phần tử $a^2$ và $b$ sinh ra một đại số tự do. Ảnh của nó là bao tuyến tính của các từ trong đó mỗi khối tối đại gồm các chữ cái $a$ liên tiếp có độ dài chẵn.
:::

::: check chk:oreq-jategaonkar

1. Chỉ ra rằng hai phần tử của vành giao hoán $k[x]$ không bao giờ sinh ra một đại số tự do.
2. Trong Trường hợp 3, bước nào không còn đúng nếu $c$ không thuộc tâm?
3. Chỉ ra rằng $R a b \cap R a b^2 = 0$ trong $k\langle a, b \rangle$.
:::
