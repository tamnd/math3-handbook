---
title: Tập Cantor
source: content/N3-real-analysis/04-compactness/07-cpt-cantor-set.md
source_hash: "c875869a"
translator: agent
reviewed_by: ""
---

Bỏ khoảng mở một phần ba ở giữa $(\tfrac13, \tfrac23)$ khỏi $[0, 1]$. Từ mỗi khoảng trong hai khoảng đóng còn lại, lại bỏ khoảng mở một phần ba ở giữa, và tiếp tục mãi. Phần còn lại là một tập compact với những tính chất đáng ngạc nhiên. Nó không có độ dài, nó không chứa khoảng nào, thế mà nó có nhiều điểm như $[0, 1]$. @exr:mtop-cantor-set đã gặp nó trong Chương 2. Mục này chứng minh các tính chất của nó bằng các công cụ của chương này.

Cho $C_0 = [0, 1]$, và với $n \ge 0$ đặt
$$ C_{n+1} = \tfrac13 C_n \cup \big(\tfrac23 + \tfrac13 C_n\big) , $$ {#eq:cpt-cantor-step}
trong đó $\tfrac13 C_n$ là tập các số $x/3$ với $x \in C_n$, và $\tfrac23 + \tfrac13 C_n$ là tập các số $\tfrac23 + x/3$. Bản sao thứ nhất nằm trong $[0, \tfrac13]$ và bản sao thứ hai nằm trong $[\tfrac23, 1]$. Vậy $C_1 = [0, \tfrac13] \cup [\tfrac23, 1]$, và $C_2$ gồm bốn khoảng độ dài $\tfrac19$ (@fig:cpt-cantor-steps). Bước @eq:cpt-cantor-step bỏ khoảng mở một phần ba ở giữa của mỗi khoảng của $C_n$, nên nó khớp với mô tả ở trên.

::: definition def:cpt-cantor-set (Tập Cantor)
**Tập Cantor** là tập $C = \bigcap_{n \ge 0} C_n$.
:::

::: lean def:cpt-cantor-set
:::

::: figure fig:cpt-cantor-steps {fig=n3-cpt-cantor-steps width=0.8}
Năm bước đầu $C_0, \dots, C_4$ của tập Cantor. Mỗi bước giữ lại hai phần ba ở ngoài của mỗi khoảng của bước trước. Bước $C_n$ gồm $2^n$ khoảng đóng độ dài $3^{-n}$, và tập Cantor là phần chung của mọi bước.
:::

Các đầu mút của các khoảng không bao giờ bị bỏ, nên $0$, $1$, $\tfrac13$, $\tfrac23$, $\tfrac19$, $\tfrac29$ và các đầu mút khác nằm trong $C$. Tập này cũng chứa nhiều điểm khác. Để thấy chúng, ta viết các số trong hệ cơ số 3.

## Các chữ số tam phân

Mỗi $x \in [0, 1]$ có thể viết dưới dạng
$$ x = \sum_{k \ge 1} a_k 3^{-k} = 0.a_1 a_2 a_3 \dots_3 , \qquad a_k \in \{0, 1, 2\} , $$
bằng phương pháp của các chữ số thập phân với 3 thay cho 10. Một số số có hai dạng như vậy, chẳng hạn $\tfrac13 = 0.1000\dots_3 = 0.0222\dots_3$. Với một từ hữu hạn $w = a_1 \dots a_n$ gồm các chữ số 0 và 2, đặt $s_w = \sum_{k=1}^n a_k 3^{-k}$ và
$$ I_w = [s_w, \, s_w + 3^{-n}] . $$
Với từ rỗng, $I_w = [0, 1]$. Khoảng $I_{w0}$ là một phần ba bên trái của $I_w$ và $I_{w2}$ là một phần ba bên phải của nó.

::: proposition prop:cpt-cantor-digits (Tập Cantor qua các chữ số)
1. Với mỗi $n$, tập $C_n$ là hợp của $2^n$ khoảng $I_w$ với $w$ là một từ độ dài $n$ gồm các chữ số 0 và 2, và các khoảng này rời nhau.
2. Một số $x$ nằm trong $C$ khi và chỉ khi $x = \sum_k a_k 3^{-k}$ với mỗi $a_k \in \{0, 2\}$. Với $x \in C$, dãy chữ số này là duy nhất.
:::

::: proof
Với phần 1, ta dùng quy nạp theo $n$. Với $n = 0$, $C_0 = [0, 1] = I_w$ với từ rỗng. Nếu khẳng định đúng với $n$, thì $\tfrac13 I_w = I_{0w}$ và $\tfrac23 + \tfrac13 I_w = I_{2w}$, vì chia cho 3 dịch mỗi chữ số sang phải một vị trí. Theo @eq:cpt-cantor-step, $C_{n+1}$ là hợp của các khoảng $I_{w'}$ với các từ $w'$ độ dài $n + 1$. Cho hai từ $w \ne w'$ độ dài $n$ khác nhau lần đầu ở vị trí $j$, với $a_j = 0$ trong $w$ và $a_j = 2$ trong $w'$. Khi đó
$$ s_{w'} - s_w \ge 2 \cdot 3^{-j} - \sum_{k = j+1}^{n} 2 \cdot 3^{-k} = 3^{-j} + 3^{-n} > 3^{-n} , $$
nên các khoảng $I_w$ và $I_{w'}$ không giao nhau.

Với phần 2, cho $x = \sum_k a_k 3^{-k}$ với mỗi $a_k \in \{0, 2\}$. Với mỗi $n$, phần đuôi $\sum_{k > n} a_k 3^{-k}$ nằm giữa $0$ và $3^{-n}$, nên $x$ nằm trong $I_{a_1 \dots a_n} \subseteq C_n$. Vậy $x \in C$. Ngược lại, cho $x \in C$. Với mỗi $n$, $x$ nằm trong đúng một khoảng $I_{w_n}$ của $C_n$, với $w_n$ độ dài $n$, theo phần 1. Khoảng $I_{w_{n+1}}$ nằm trong khoảng của $C_n$ được gọi tên bởi $n$ chữ cái đầu của $w_{n+1}$, nên từ đó là $w_n$. Vậy các từ $w_n$ kéo dài lẫn nhau, và chúng là $n$ chữ cái đầu của một dãy $(a_k)$. Vì $x$ và $s_{w_n}$ đều nằm trong $I_{w_n}$, ta có $|x - s_{w_n}| \le 3^{-n}$, và do đó $x = \sum_k a_k 3^{-k}$. Hai dãy khác nhau gồm các chữ số 0 và 2 khác nhau lần đầu ở một vị trí $j$ nào đó, và khi đó chúng gọi tên hai khoảng rời nhau của $C_j$. Vậy chúng cho các số khác nhau.
:::

::: lean prop:cpt-cantor-digits
:::

Vậy các điểm của $C$ là các số có chữ số tam phân tránh $1$, trong đó với một đầu mút như $\tfrac13$ ta lấy dạng $0.0222\dots_3$. Chẳng hạn $\tfrac{1}{10} = 0.\overline{0022}_3$, với khối $0022$ lặp lại, nên $\tfrac{1}{10} \in C$. Số $\tfrac12 = 0.111\dots_3$ chỉ có dạng này, và nó không nằm trong $C$, vì nó nằm trong khoảng một phần ba ở giữa đầu tiên. @fig:cpt-cantor-tree biểu diễn các chữ số như một cây: mỗi điểm của $C$ là một đường đi vô hạn từ gốc.

::: figure fig:cpt-cantor-tree {fig=n3-cpt-cantor-tree width=0.55}
Các khoảng của các bước đầu của tập Cantor dưới dạng một cây. Mỗi khoảng $I_w$ có hai con, một phần ba bên trái $I_{w0}$ và một phần ba bên phải $I_{w2}$ của nó, và các cạnh mang chữ số mới. Một điểm của tập Cantor là một đường đi xuống cây không có điểm cuối, và các chữ số của nó là các nhãn trên đường đi.
:::

Phần 2 cho một song ánh $\varphi$ từ tập $\{0, 1\}^{\mathbb{N}}$ các dãy gồm các số 0 và 1 lên $C$:
$$ \varphi(\sigma) = \sum_{k \ge 1} 2 \sigma_k 3^{-k} . $$ {#eq:cpt-cantor-map}
Nếu $\sigma$ và $\tau$ trùng nhau ở $n$ số hạng đầu, thì $\varphi(\sigma)$ và $\varphi(\tau)$ nằm trong cùng một khoảng của $C_n$, và $|\varphi(\sigma) - \varphi(\tau)| \le 3^{-n}$. Nếu chúng khác nhau lần đầu ở vị trí $n$, hai điểm nằm trong hai phần ba $I_{w0}$ và $I_{w2}$ của một khoảng, và chúng cách nhau ít nhất $3^{-n}$. Vậy một dãy các điểm của $C$ hội tụ khi và chỉ khi các dãy chữ số của chúng trùng nhau trên các từ đầu ngày càng dài. Đây là sự hội tụ trong không gian compact $\{0, 1\}^{\mathbb{N}}$ của @ex:cpt-products.

## Các tính chất của tập Cantor

::: theorem thm:cpt-cantor-set (Tập Cantor)
Tập Cantor $C$ là compact, nó không có điểm cô lập, nó không chứa khoảng nào có độ dài dương, và nó không đếm được.
:::

::: proof
Mỗi $C_n$ là một hợp hữu hạn các khoảng đóng, nên nó đóng. Giao $C$ là đóng, và nó nằm trong $[0, 1]$, nên nó compact theo @thm:cpt-heine-borel.

Cho $J$ là một khoảng có độ dài dương nằm trong $C$. Với mỗi $n$, $J$ nằm trong $C_n$. Nó không thể giao hai khoảng của $C_n$, vì khi đó nó sẽ chứa khe giữa chúng, mà khe này không nằm trong $C_n$. Vậy $J$ nằm trong một khoảng của $C_n$, và độ dài của nó không vượt quá $3^{-n}$. Điều này đúng với mỗi $n$, mâu thuẫn với việc $J$ có độ dài dương.

Cho $x \in C$, với các chữ số $a_k \in \{0, 2\}$. Với mỗi $k$, cho $x_k$ là số có cùng các chữ số trừ ở vị trí $k$, nơi $0$ và $2$ được đổi chỗ cho nhau. Khi đó $x_k \in C$ theo @prop:cpt-cantor-digits, $x_k \ne x$, và $|x_k - x| = 2 \cdot 3^{-k}$. Vậy mỗi hình cầu quanh $x$ chứa các điểm của $C$ khác $x$, và $x$ không phải là một điểm cô lập của $C$.

Tập $C$ đóng trong không gian đầy đủ $\mathbb{R}$, nên nó đầy đủ theo @thm:cmpl-closed-subspace. Nó khác rỗng và không có điểm cô lập. Theo lập luận của @sec:cmpl-nested, không có dãy nào liệt kê hết mọi điểm của $C$. Vậy $C$ không đếm được.
:::

Một tập đóng không có điểm cô lập được gọi là một [tập hoàn hảo]{.idx}, nên tập Cantor là một tập hoàn hảo compact. Vì nó không chứa khoảng nào, phần trong của nó là rỗng (@def:mtop-interior). @exr:cpt-cantor-uncountable cho một chứng minh thứ hai rằng $C$ không đếm được, bằng các chữ số và lập luận đường chéo.

Tập $C$ nhỏ theo một nghĩa và lớn theo một nghĩa khác. $2^n$ khoảng của $C_n$ có tổng độ dài $(2/3)^n$, dần tới $0$. Vậy $C$ nằm trong các hợp hữu hạn các khoảng có tổng độ dài nhỏ tùy ý, và Chương 13 nói rằng $C$ có độ đo không. Mặt khác, ánh xạ biến $\sum_k a_k 3^{-k}$, với các chữ số $a_k \in \{0, 2\}$, thành $\sum_k (a_k / 2) 2^{-k}$ ánh xạ $C$ lên $[0, 1]$, vì mỗi số của $[0, 1]$ có một dạng nhị phân. Vậy $C$ có ít nhất nhiều điểm như $[0, 1]$. Chương 12 thác triển ánh xạ này thành một hàm tăng liên tục trên $[0, 1]$, hàm Cantor.

## Đếm hộp

$C$ lớn đến đâu ở một thang đo nhỏ? Cho $N(s)$ là số nhỏ nhất các khoảng độ dài $s$ phủ $C$. $2^n$ khoảng của $C_n$ cho $N(3^{-n}) \le 2^n$. Các khe giữa các khoảng của $C_n$ có độ dài ít nhất $3^{-n}$, nên một khoảng độ dài $3^{-n}$ giao nhiều nhất hai khoảng trong số đó. Mỗi khoảng của $C_n$ chứa các điểm của $C$, nên một phủ của $C$ bằng các khoảng độ dài $3^{-n}$ cần ít nhất $2^{n-1}$ khoảng. Vậy
$$ 2^{n-1} \le N(3^{-n}) \le 2^n , \qquad \frac{\log N(3^{-n})}{\log 3^n} \to \frac{\log 2}{\log 3} \approx 0.6309 . $$ {#eq:cpt-cantor-boxes}
Với một khoảng, cùng tỉ số đó dần tới $1$, và với một hình vuông trong mặt phẳng, được phủ bằng các hình vuông cạnh $s$, nó dần tới $2$. Giới hạn của tỉ số $\log N(s) / \log(1/s)$ khi $s \to 0$ là số chiều đếm hộp của một tập, và @exr:cpt-box-dimension chứng minh rằng nó bằng $\log 2 / \log 3$ với $C$. Tập Cantor có số chiều nằm giữa số chiều của một điểm và số chiều của một đường thẳng.

Gói Go ước lượng số chiều từ dữ liệu. Nó lấy $2^{14}$ đầu mút trái của các khoảng của $C_{14}$, và với $n = 4, \dots, 20$ nó đếm các hộp $[j s, (j + 1) s)$ cạnh $s = 2^{-n}$ chứa một trong số chúng. Việc đếm là một dòng cho mỗi điểm:

```go file=examples/N3/cover/cover.go region=boxes
seen[int64(math.Floor(x/s))] = true
```

Số hộp tăng từ $10$ hộp cạnh $\tfrac{1}{16}$ đến $11281$ hộp cạnh $2^{-20}$. Một đường thẳng bình phương tối thiểu qua các điểm $(n \log 2, \log N_n)$ có hệ số góc $0.6295$, gần với $\log 2 / \log 3$. Các hộp cạnh $2^{-n}$ không khớp với các phần ba của cách dựng, nên số hộp không phải là các lũy thừa đúng của 2, nhưng hệ số góc vẫn tìm ra số chiều.

## Mọi không gian mêtric compact đều đến từ tập Cantor

Không gian $\{0, 1\}^{\mathbb{N}}$, và do đó tập Cantor, có một vai trò phổ dụng trong các không gian mêtric compact. Một định lý của Alexandroff và Hausdorff nói rằng mỗi không gian mêtric compact khác rỗng $K$ là ảnh của $C$ qua một ánh xạ liên tục từ $C$ lên $K$ [@kechris1995]. Khoảng $[0, 1]$ là một ví dụ, nhờ ánh xạ với các chữ số nhị phân ở trên. Chương 5 nghiên cứu các ánh xạ liên tục giữa các không gian mêtric, và @exr:cpt-cantor-image phác thảo chứng minh.

::: check chk:cpt-cantor-set
1. Những số nào trong các số $\tfrac14$, $\tfrac{3}{10}$, $\tfrac{5}{9}$ và $\tfrac{7}{9}$ nằm trong $C$?
2. Chứng minh rằng $C$ đối xứng: $x \in C$ khi và chỉ khi $1 - x \in C$.
3. $C_{10}$ có bao nhiêu khoảng, và tổng độ dài của chúng là bao nhiêu?
:::
