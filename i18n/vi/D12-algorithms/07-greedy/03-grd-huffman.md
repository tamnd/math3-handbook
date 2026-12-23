---
title: "Mã Huffman"
source: content/D12-algorithms/07-greedy/03-grd-huffman.md
source_hash: "dbe79cc9"
translator: agent
reviewed_by: ""
---

## Mã tiền tố và cây

Một máy tính lưu văn bản dưới dạng các xâu bit. Một mã có độ dài cố định cho mỗi chữ cái trong $n$ chữ cái một từ gồm $\lceil \log_2 n \rceil$ bit. Từ “abracadabra” có năm chữ cái $a, b, c, d, r$, nên một mã cố định cần 3 bit cho mỗi chữ cái và tổng cộng 33 bit. Nhưng $a$ xuất hiện năm lần và $c$ một lần. Một mã có các từ ngắn cho các chữ cái thường gặp và các từ dài cho các chữ cái hiếm có thể làm tốt hơn. Các từ vẫn phải đọc lại được mà không cần dấu phân cách, và mã tiền tố làm được điều này.

::: definition def:grd-prefix-code (Mã tiền tố)
Một mã nhị phân cho mỗi chữ cái của một bảng chữ cái một từ khác rỗng trên $\{0, 1\}$, gọi là từ mã của nó. Nó là một **mã tiền tố** nếu không từ mã nào là tiền tố của một từ mã khác. Với các tần số $f_1, \dots, f_n > 0$ của các chữ cái và các từ mã có độ dài $\ell_1, \dots, \ell_n$, chi phí của mã là $\sum_i f_i \ell_i$.
:::

::: lean def:grd-prefix-code
:::

Một mã tiền tố là một cây nhị phân. Bắt đầu tại gốc, và đi xuống con trái với 0 và xuống con phải với 1. Mỗi từ mã dẫn tới một nút, và điều kiện tiền tố nói rằng không từ mã nào dẫn tới một tổ tiên của nút của từ mã khác. Vậy ta có thể lấy các từ mã là các lá, và độ dài $\ell_i$ là độ sâu của lá $i$. Để đọc một xâu, đi xuống từ gốc, xuất ra một chữ cái tại mỗi lá, và nhảy về gốc. Chi phí là số bit của một văn bản trong đó chữ cái $i$ xuất hiện $f_i$ lần.

Một cây tối ưu là đầy đủ: mỗi nút trong có hai con. Thật vậy, nếu một nút có một con, thì con đó cùng cây con của nó có thể dời lên một mức. Việc này làm ngắn mỗi từ mã ở bên dưới và giữ mã là một mã tiền tố.

## Bất đẳng thức Kraft

Các từ mã ngắn thì khan hiếm. Các từ độ dài 1 là $0$ và $1$, và nếu cả hai đều là từ mã thì không còn chỗ cho từ nào nữa. **Bất đẳng thức Kraft** làm cho điều này chính xác.

::: proposition prop:grd-kraft (Bất đẳng thức Kraft)
Một mã tiền tố có các độ dài $\ell_1, \dots, \ell_n$ thỏa mãn $\sum_i 2^{-\ell_i} \le 1$. Ngược lại, với mọi số nguyên dương $\ell_1, \dots, \ell_n$ có $\sum_i 2^{-\ell_i} \le 1$, tồn tại một mã tiền tố có các độ dài này.
:::

::: proof
Cho $\ell = \max_i \ell_i$. Một từ mã độ dài $\ell_i$ là tiền tố của đúng $2^{\ell - \ell_i}$ từ độ dài $\ell$. Với một mã tiền tố, các tập từ này rời nhau, vì một từ độ dài $\ell$ có hai từ mã làm tiền tố sẽ làm từ mã ngắn hơn thành tiền tố của từ mã dài hơn. Vậy $\sum_i 2^{\ell - \ell_i} \le 2^\ell$, và bất đẳng thức được suy ra.

Với chiều ngược lại, sắp xếp các độ dài sao cho $\ell_1 \le \dots \le \ell_n$, và đặt $c_i = \sum_{k < i} 2^{-\ell_k}$. Khi đó $c_i < 1$ và $c_i$ là một bội của $2^{-\ell_i}$, vì $\ell_k \le \ell_i$ với $k < i$. Cho từ mã $i$ là $\ell_i$ chữ số nhị phân của $c_i$ sau dấu phẩy. Các phân số nhị phân có các chữ số bắt đầu bằng từ này tạo thành khoảng $[c_i, c_i + 2^{-\ell_i})$. Các khoảng này rời nhau, vì $c_{i+1} = c_i + 2^{-\ell_i}$. Nếu từ mã $i$ là tiền tố của từ mã $j$, thì $c_j$ sẽ nằm trong khoảng của $i$. Vậy mã là một mã tiền tố.
:::

::: lean prop:grd-kraft
:::

Với “abracadabra”, mã $a = 0$, $b = 110$, $c = 100$, $d = 101$, $r = 111$ có tổng Kraft $\frac12 + 4 \cdot \frac18 = 1$, và chi phí của nó là $5 \cdot 1 + 6 \cdot 3 = 23$ bit. Tổng bằng 1 với mọi cây đầy đủ, vì mỗi nút trong chuyển trọng số của nó xuống hai con.

## Thuật toán Huffman

Cây nào có chi phí nhỏ nhất? Thuật toán Huffman dựng nó từ dưới lên. Nó gộp hai chữ cái có tần số nhỏ nhất thành một chữ cái mới, có tần số bằng tổng của chúng, và lặp lại. Một **mã Huffman** là một mã mà thuật toán cho ra. Một đống min chứa các cây của rừng, với khóa là tổng tần số của chúng.

::: algorithm alg:grd-huffman (Thuật toán Huffman)
Đầu vào: các chữ cái $1, \dots, n$ với các tần số $f_1, \dots, f_n > 0$, với $n \ge 2$.

1. đưa mỗi chữ cái vào một đống min $Q$ dưới dạng một cây một nút, với khóa là tần số của nó
2. chừng nào $Q$ chứa nhiều hơn một cây:
3. $\quad$ lấy hai cây $x$ và $y$ có khóa nhỏ nhất ra khỏi $Q$
4. $\quad$ tạo một cây mới $z$ với các cây con $x$ và $y$, và chèn nó với khóa $f_x + f_y$
5. trả về cây trong $Q$; các cạnh trái mang 0 và các cạnh phải mang 1
:::

```go file=examples/D12/greedy/huffman.go region=huffman
h := &forest{}
for i, fi := range f {
    heap.Push(h, &node{freq: fi, letter: i})
}
for h.Len() > 1 { // merge the two trees of least frequency
    x := heap.Pop(h).(*node)
    y := heap.Pop(h).(*node)
    heap.Push(h, &node{freq: x.freq + y.freq, letter: -1, left: x, right: y})
}
```

Vòng lặp chạy $n - 1$ lần, và mỗi lượt thực hiện ba thao tác đống. Vậy thuật toán mất $O(n \log n)$ bước (@prop:dst-heap-ops). @fig:grd-huffman cho thấy cây của “abracadabra”. Thuật toán gộp $c$ và $d$ thành một cây có trọng số 2, rồi $b$ và $r$ thành một cây có trọng số 4. Sau đó nó gộp hai cây này thành một cây có trọng số 6, và cuối cùng gộp $a$ với cây đó.

::: figure fig:grd-huffman {fig=d12-grd-huffman width=0.8}
Cây Huffman của “abracadabra”, với các tần số $a = 5$, $b = 2$, $r = 2$, $c = 1$ và $d = 1$. Mỗi nút ghi trọng số của nó, các nút trong ghi thứ tự của các lần gộp, và các lá ghi từ mã của chúng. Cây tốn 23 bit, so với 33 bit của một mã có độ dài cố định.
:::

Các trường hợp bằng nhau có thể được phân định theo cách bất kỳ. Các cách phân định khác nhau cho các cây khác nhau, nhưng tất cả đều có cùng chi phí nhỏ nhất. Trong ví dụ, lần gộp thứ hai có thể nối $b$ với cây của $c$ và $d$. Khi đó ta được $a = 0$, $r = 10$, $b = 110$, $c = 1110$ và $d = 1111$, với chi phí lại là $5 + 4 + 6 + 4 + 4 = 23$.

## Mã Huffman là tối ưu

Chứng minh có hai phần của @sec:grd-greedy. Một lập luận trao đổi cho thấy lần gộp đầu tiên là an toàn. Phần còn lại là một bài toán nhỏ hơn cùng loại.

::: lemma lem:grd-siblings (Hai chữ cái hiếm là anh em) {lean="none: phát biểu dùng các mã tiền tố tối ưu dưới dạng cây nhị phân, mà thư viện này chưa phát biểu"}
Cho $x$ và $y$ là hai chữ cái có tần số nhỏ nhất. Một mã tiền tố tối ưu nào đó có các từ mã của $x$ và $y$ là hai lá có cùng cha, ở độ sâu lớn nhất của cây.
:::

::: proof
Lấy một cây tối ưu $T$. Nó đầy đủ, như ta đã chứng minh ở trên. Cho $a$ là một lá có độ sâu lớn nhất. Cha của nó có một con thứ hai $b$, và $b$ là một lá, vì một con của $b$ sẽ sâu hơn $a$. Sau khi đổi tên $a$ và $b$, ta có thể giả sử $y \ne a$. Đổi chỗ $x$ với $a$. Chi phí thay đổi một lượng $(f_a - f_x)(\ell_x - \ell_a)$, trong đó $\ell$ là độ sâu trong $T$. Thừa số thứ nhất ít nhất là 0, vì $f_x$ nhỏ nhất, và thừa số thứ hai nhiều nhất là 0, vì $a$ sâu nhất. Vậy chi phí không tăng. Đổi chỗ $y$ với $b$ theo cùng cách. Cây mới là tối ưu, và $x$ và $y$ là anh em ở độ sâu lớn nhất.
:::

::: theorem thm:grd-huffman (Mã Huffman là tối ưu) {lean="none: chứng minh cần hai chữ cái hiếm của một mã tối ưu, mà thư viện này chưa phát biểu"}
Với $n \ge 2$ chữ cái, @alg:grd-huffman cho một mã tiền tố có chi phí nhỏ nhất.
:::

::: proof
Ta dùng quy nạp theo $n$. Với $n = 2$, thuật toán cho các từ mã 0 và 1, với chi phí $f_1 + f_2$, và mọi mã đều tốn ít nhất chừng này. Cho $n \ge 3$, và cho $x$ và $y$ là hai chữ cái mà thuật toán gộp đầu tiên. Thay chúng bằng một chữ cái mới $z$ với $f_z = f_x + f_y$. Phần còn lại của thuật toán là thuật toán trên bảng chữ cái $n - 1$ chữ cái này, nên theo quy nạp nó cho một cây tối ưu $H'$ cho bảng chữ cái đó. Cây $H$ của thuật toán là $H'$ với lá $z$ được thay bằng một nút trong có các con $x$ và $y$.

Với mọi cây $T$ trong đó $x$ và $y$ là anh em, cho $T'$ là $T$ với cha của chúng được biến thành một lá $z$. Khi đó $\mathrm{cost}(T) = \mathrm{cost}(T') + f_x + f_y$, vì $x$ và $y$ ở thấp hơn $z$ một mức. Theo @lem:grd-siblings, một cây tối ưu $T$ nào đó có $x$ và $y$ là anh em. Vậy
$$\mathrm{cost}(H) = \mathrm{cost}(H') + f_x + f_y \le \mathrm{cost}(T') + f_x + f_y = \mathrm{cost}(T),$$
và $H$ là tối ưu.
:::

Việc nén có thể đi xa tới đâu? Cho $p_i = f_i / N$, trong đó $N = \sum_i f_i$, và cho $L = \sum_i p_i \ell_i$ là độ dài trung bình của một từ mã. Entropy của Shannon là $H = -\sum_i p_i \log_2 p_i$. Mọi mã tiền tố có $L \ge H$, và các độ dài $\ell_i = \lceil -\log_2 p_i \rceil$ thỏa mãn bất đẳng thức Kraft và cho $L < H + 1$. Một mã Huffman tốt ít nhất bằng mã này, nên nó có $H \le L < H + 1$. Ta phát biểu các cận này mà không chứng minh [@shannon1948]. Với “abracadabra”, $H \approx 2.040$ và $L = 23/11 \approx 2.091$ bit cho mỗi chữ cái.

::: check chk:grd-huffman
1. $\{0, 10, 110, 111\}$ có phải là một mã tiền tố không? $\{0, 01, 11\}$ thì sao? Cho tổng Kraft của mỗi mã.
2. Dựng một mã Huffman cho các tần số $1, 1, 1, 1$. Chi phí của nó là bao nhiêu?
3. Các độ dài $1, 2, 2, 3$: có mã tiền tố nào có các độ dài này không?
:::
