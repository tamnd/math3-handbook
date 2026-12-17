---
title: σ-đại số sinh bởi một họ và tập Borel
source: content/N6-measure/02-sigma-algebras/02-salg-generated.md
source_hash: "084b117e"
translator: agent
reviewed_by: ""
---

Ta hiếm khi liệt kê một σ-đại số theo từng phần tử. Ta nêu tên vài tập mà ta muốn đo, chẳng hạn các khoảng, rồi lấy σ-đại số nhỏ nhất chứa chúng. Mục này chỉ ra rằng σ-đại số nhỏ nhất như thế tồn tại, tính nó trên một tập hữu hạn, và dùng nó để định nghĩa các tập Borel.

## σ-đại số nhỏ nhất chứa một họ

Bắt đầu với một trường hợp hữu hạn. Cho $X = \{1, \dots, 6\}$ và giả sử ta muốn đo $A = \{1, 2, 3, 4\}$ và $B = \{3, 4, 5\}$. Hãy xếp các điểm theo câu trả lời của chúng cho hai câu hỏi "điểm có nằm trong $A$ không?" và "điểm có nằm trong $B$ không?":

| trong $A$ | trong $B$ | các điểm |
| --- | --- | --- |
| có | không | $\{1, 2\} = A \setminus B$ |
| có | có | $\{3, 4\} = A \cap B$ |
| không | có | $\{5\} = B \setminus A$ |
| không | không | $\{6\} = (A \cup B)^c$ |

Mỗi lớp trong bốn lớp được dựng từ $A$ và $B$ bằng phép lấy phần bù và phép giao, nên mỗi σ-đại số chứa $A$ và $B$ đều chứa cả bốn lớp và mọi hợp của chúng. Ngoài ra $2^4 = 16$ hợp của các lớp lập thành một σ-đại số theo phần 3 của @ex:salg-examples, và σ-đại số này chứa $A = \{1, 2\} \cup \{3, 4\}$ và $B = \{3, 4\} \cup \{5\}$. Vì vậy $16$ tập này lập thành σ-đại số nhỏ nhất chứa $A$ và $B$. Tập $\{1\}$ không nằm trong số đó: không có phép đo nào bằng $A$ và $B$ tách được điểm $1$ khỏi điểm $2$.

Với một họ vô hạn ta không thể xếp các điểm theo hữu hạn câu trả lời. Thay vào đó ta dùng phép giao.

::: lemma lem:salg-intersection (Giao của các σ-đại số)
Cho $\mathcal{A}_i$, với $i$ thuộc một tập chỉ số $I \ne \emptyset$, là các σ-đại số trên $X$. Khi đó $\bigcap_{i \in I} \mathcal{A}_i$, họ các tập nằm trong mọi $\mathcal{A}_i$, là một σ-đại số trên $X$.
:::

::: proof
Tập $X$ nằm trong mỗi $\mathcal{A}_i$. Nếu $E$ nằm trong mỗi $\mathcal{A}_i$ thì $E^c$ cũng vậy. Nếu $E_1, E_2, \dots$ nằm trong mỗi $\mathcal{A}_i$ thì hợp của chúng cũng vậy.
:::

::: definition def:salg-generated (σ-đại số sinh bởi một họ)
Cho $\mathcal{C}$ là một họ các tập con của $X$. **σ-đại số sinh bởi một họ** $\mathcal{C}$ là giao $\sigma(\mathcal{C})$ của mọi σ-đại số trên $X$ chứa $\mathcal{C}$. Họ $\mathcal{C}$ là một họ sinh của $\sigma(\mathcal{C})$.
:::

Tập lũy thừa chứa $\mathcal{C}$, nên phép giao được lấy trên một tập khác rỗng các σ-đại số, và $\sigma(\mathcal{C})$ là một σ-đại số theo @lem:salg-intersection. Nó chứa $\mathcal{C}$, và nó nằm trong mọi σ-đại số chứa $\mathcal{C}$. Vì vậy nó là σ-đại số nhỏ nhất chứa $\mathcal{C}$. Từ đây suy ra hai quy tắc mà ta dùng liên tục:

1. nếu $\mathcal{C} \subseteq \mathcal{A}$ và $\mathcal{A}$ là một σ-đại số thì $\sigma(\mathcal{C}) \subseteq \mathcal{A}$;
2. nếu $\mathcal{C} \subseteq \sigma(\mathcal{D})$ và $\mathcal{D} \subseteq \sigma(\mathcal{C})$ thì $\sigma(\mathcal{C}) = \sigma(\mathcal{D})$.

Định nghĩa không liệt kê các phần tử. Trên một họ hữu hạn, việc xếp theo câu trả lời liệt kê được chúng.

::: proposition prop:salg-atoms (Các nguyên tử của một họ hữu hạn)
Cho $\mathcal{C} = \{C_1, \dots, C_n\}$ là một họ hữu hạn các tập con của $X$. Gọi hai điểm của $X$ là tương đương nếu mỗi $C_j$ chứa cả hai hoặc không chứa điểm nào. Các lớp của quan hệ này là các nguyên tử của $\mathcal{C}$. Có $k \le 2^n$ nguyên tử, và $\sigma(\mathcal{C})$ là họ mọi hợp của các nguyên tử. Vì vậy $\sigma(\mathcal{C})$ có đúng $2^k$ phần tử.
:::

::: proof
Với một điểm $x$ đặt $D_j = C_j$ nếu $x \in C_j$ và $D_j = C_j^c$ nếu ngược lại. Nguyên tử của $x$ là $D_1 \cap \dots \cap D_n$, nên nó nằm trong $\sigma(\mathcal{C})$. Một nguyên tử được xác định bởi $n$ câu trả lời của nó, nên có nhiều nhất $2^n$ nguyên tử. Các nguyên tử rời nhau và phủ $X$, nên các hợp của nguyên tử lập thành một σ-đại số theo phần 3 của @ex:salg-examples. Mỗi $C_j$ là hợp của các nguyên tử có câu trả lời "có" cho $C_j$, nên σ-đại số này chứa $\mathcal{C}$, và do đó chứa $\sigma(\mathcal{C})$. Mỗi hợp của nguyên tử là một hợp hữu hạn của các phần tử của $\sigma(\mathcal{C})$, nên hai họ bằng nhau. Các tập nguyên tử khác nhau có hợp khác nhau, vì các nguyên tử rời nhau và khác rỗng, nên có $2^k$ hợp.
:::

::: algorithm alg:salg-generate (σ-đại số sinh bởi một họ trên một tập hữu hạn)
1. cho các tập con $C_1, \dots, C_n$ của $\{0, \dots, N - 1\}$
2. với mỗi điểm $p$, viết từ gồm $n$ câu trả lời "$p$ có nằm trong $C_j$ không?"
3. đặt các điểm có cùng một từ vào một nguyên tử; gọi $P_1, \dots, P_k$ là các nguyên tử
4. với mỗi tập con $S$ của $\{1, \dots, k\}$
5. | xuất ra hợp của các nguyên tử $P_i$ với $i \in S$
:::

Gói `sigma` lưu một tập con của một tập có nhiều nhất $64$ điểm dưới dạng các bit của một từ 64 bit. Bước 2 và 3 là hàm `Atoms`:

```go file=examples/N6/sigma/sigma.go region=atoms
byKey := map[string]Set{}
var keys []string
for p := 0; p < n; p++ {
    key := make([]byte, len(family)) // the answers for the point p
    for j, a := range family {
        if a>>uint(p)&1 == 1 {
            key[j] = '1'
        } else {
            key[j] = '0'
        }
    }
    k := string(key)
    if _, seen := byKey[k]; !seen {
        keys = append(keys, k)
    }
    byKey[k] |= 1 << uint(p)
}
atoms := make([]Set, 0, len(keys))
for _, k := range keys {
    atoms = append(atoms, byKey[k])
}
```

Bước 4 và 5 chạy qua $2^k$ cách chọn nguyên tử, xem như các bit của một số:

```go file=examples/N6/sigma/sigma.go region=generate
out := make([]Set, 0, 1<<uint(k))
for choice := 0; choice < 1<<uint(k); choice++ {
    var s Set
    for i := 0; i < k; i++ {
        if choice>>uint(i)&1 == 1 {
            s |= atoms[i]
        }
    }
    out = append(out, s)
}
```

Chi phí là $N n$ bước cho các nguyên tử và $2^k N$ bước cho đầu ra, trong đó $N$ là số điểm. Đầu ra có $2^k$ tập, nên không phương pháp nào có thể nhanh hơn nhiều. Bài kiểm thử kiểm tra ví dụ ở trên, $8$ tập của @fig:salg-opening và $200$ họ ngẫu nhiên trên $10$ điểm. Với mỗi trường hợp, nó kiểm tra rằng đầu ra chứa họ đã cho, có $2^k$ phần tử, và đóng với phép lấy phần bù và phép hợp.

## Tập Borel

Trên đường thẳng thực, ta muốn đo được ít nhất là các khoảng. Trên một [[metric-space|không gian mêtric]], và trên bất kỳ không gian nào có một tôpô, ta muốn đo được các tập mở.

::: definition def:salg-borel (σ-đại số Borel)
Cho $X$ là một không gian tôpô (@def:tsp-topology). **σ-đại số Borel** $\mathcal{B}(X)$ là σ-đại số sinh bởi các tập mở của $X$. Các phần tử của nó là các **tập Borel** của $X$.
:::

Vì vậy các tập đóng là tập Borel, vì chúng là phần bù của các tập mở. Một giao đếm được của các tập mở, một [[g-delta-set|tập $G_\delta$]] (@def:baire-g-delta), là một tập Borel, và một hợp đếm được của các tập đóng, một [[f-sigma-set|tập $F_\sigma$]] (@def:baire-f-sigma), cũng vậy. Các số hữu tỉ lập thành một tập $F_\sigma$, là hợp của các tập một điểm $\{q\}$ với $q \in \mathbb{Q}$, và các số vô tỉ lập thành một tập $G_\delta$. Theo @prop:baire-rationals các số hữu tỉ không lập thành một tập $G_\delta$, nên hai lớp này khác nhau. Các hợp đếm được của tập $G_\delta$ cho các tập $G_{\delta\sigma}$, các giao đếm được của tập $F_\sigma$ cho các tập $F_{\sigma\delta}$, và cứ thế tiếp tục. @fig:salg-generated vẽ các bước đầu tiên. Các bước này không kết thúc sau hữu hạn lần: cần một bước cho mỗi số thứ tự đếm được để đạt tới mọi tập Borel.

::: figure fig:salg-generated {fig=n6-salg-generated width=0.85}
Các lớp đầu tiên của tập Borel của $\mathbb{R}$. Các tập mở và tập đóng nằm trong cả $G_\delta$ lẫn $F_\sigma$. Các số vô tỉ là $G_\delta$ và không là $F_\sigma$, các số hữu tỉ là $F_\sigma$ và không là $G_\delta$. Các hợp và giao đếm được dựng nên các lớp lớn hơn $G_{\delta\sigma}$, $F_{\sigma\delta}$ và nhiều hơn nữa, tất cả đều nằm trong các tập Borel.
:::

Trên $\mathbb{R}$ có nhiều họ sinh ra cùng một σ-đại số. Ta chứng minh điều đó cho các họ mà ta dùng nhiều nhất.

::: proposition prop:salg-borel-generators (Các họ sinh của tập Borel trên đường thẳng)
Mỗi họ sau đây sinh ra $\mathcal{B}(\mathbb{R})$:

1. các khoảng mở $(a, b)$;
2. các khoảng nửa mở $(a, b]$;
3. các nửa đường thẳng $(-\infty, x]$;
4. các tập đóng.

Mỗi họ có thể được thu hẹp về các $a$, $b$ và $x$ hữu tỉ.
:::

::: proof
Gọi bốn σ-đại số được sinh ra là $\mathcal{A}_1, \dots, \mathcal{A}_4$. Ta chứng minh mỗi σ-đại số đó bằng $\mathcal{B} = \mathcal{B}(\mathbb{R})$ nhờ quy tắc 2 ở trên.

Mỗi khoảng mở là tập mở, nên $\mathcal{A}_1 \subseteq \mathcal{B}$. Mỗi tập mở $U$ của $\mathbb{R}$ là hợp của các khoảng mở có đầu mút hữu tỉ nằm trong $U$: với $x \in U$ có $r > 0$ sao cho $(x - r, x + r) \subseteq U$, và có các số hữu tỉ $a, b$ với $x - r < a < x < b < x + r$. Chỉ có đếm được các khoảng như vậy, vì có đếm được các cặp số hữu tỉ (@thm:rationals-countable). Vì vậy $U \in \mathcal{A}_1$, và $\mathcal{B} \subseteq \mathcal{A}_1$. Đây cũng là phần 2 của @exr:mtop-open-sets-of-r.

Khoảng $(a, b] = \bigcap_n \left(a, b + \frac1n\right)$ thuộc $\mathcal{A}_1$, và $(a, b) = \bigcup_n \left(a, b - \frac1n\right]$ thuộc $\mathcal{A}_2$, với $n$ đủ lớn để $b - \frac1n > a$. Vì vậy $\mathcal{A}_1 = \mathcal{A}_2$. Tiếp theo, $(a, b] = (-\infty, b] \setminus (-\infty, a]$ thuộc $\mathcal{A}_3$, và $(-\infty, x] = \bigcup_n (x - n, x]$ thuộc $\mathcal{A}_2$, nên $\mathcal{A}_2 = \mathcal{A}_3$. Cuối cùng, các tập đóng là phần bù của các tập mở, nên $\mathcal{A}_4 = \mathcal{B}$.

Với đầu mút hữu tỉ, các bước trên vẫn đúng khi thay $b + \frac1n$ bằng các số hữu tỉ $b_n$ giảm về $b$, và tương tự.
:::

Mặt phẳng và $\mathbb{R}^n$ cũng làm như vậy, với các hộp thay cho các khoảng. Một hộp nhị phân cấp $k$ trong $\mathbb{R}^n$ là một hộp
$$ \left[\frac{j_1}{2^k}, \frac{j_1 + 1}{2^k}\right) \times \dots \times \left[\frac{j_n}{2^k}, \frac{j_n + 1}{2^k}\right) $$
với các số nguyên $j_1, \dots, j_n$. Hai hộp nhị phân hoặc rời nhau hoặc hộp này nằm trong hộp kia. Có đếm được các hộp như vậy.

::: proposition prop:salg-dyadic (Tập mở của không gian là hợp của các hộp nhị phân)
Mỗi tập mở $U$ của $\mathbb{R}^n$ là hợp của các hộp nhị phân có bao đóng nằm trong $U$, và cũng là một hợp đếm được của các hộp nhị phân rời nhau. Vì vậy $\mathcal{B}(\mathbb{R}^n)$ được sinh bởi các hộp nhị phân, và cũng bởi các hộp $(a_1, b_1] \times \dots \times (a_n, b_n]$.
:::

::: proof
Ta dùng các hộp nhị phân cấp $k \ge 0$, có cạnh không quá $1$. Cho $x \in U$, và cho $r > 0$ sao cho hình cầu $B(x, r)$ nằm trong $U$. Một hộp nhị phân cấp $k$ có đường kính $\sqrt{n} \, 2^{-k}$. Lấy $k$ với $\sqrt{n} \, 2^{-k} < r$. Hộp cấp $k$ chứa $x$ có bao đóng nằm trong $B(x, r) \subseteq U$. Vì vậy $U$ là hợp của các hộp cấp ít nhất $0$ có bao đóng nằm trong $U$. Gọi một hộp như thế là cực đại nếu không có hộp như thế nào lớn hơn chứa nó. Một hộp cấp $k$ nằm trong đúng một hộp nhị phân ở mỗi cấp $0, \dots, k$, và hộp lớn nhất trong số đó có bao đóng nằm trong $U$ là cực đại. Vì vậy $U$ là hợp của các hộp cực đại. Hai hộp cực đại thì rời nhau, vì nếu không thì hộp này nằm trong hộp kia. Vì vậy $U$ là một hợp đếm được của các hộp nhị phân rời nhau, và $U \in \sigma(\text{các hộp nhị phân})$. Ngược lại, mỗi hộp nhị phân $\prod_i [a_i, b_i)$ là giao của các hộp mở $\prod_i (a_i - \frac1m, b_i)$, $m \ge 1$, nên nó là một tập Borel.

Cùng chứng minh đó với các hộp $\prod_i (j_i 2^{-k}, (j_i + 1) 2^{-k}]$, mở ở bên trái, viết $U$ thành một hợp đếm được của các hộp $(a_1, b_1] \times \dots \times (a_n, b_n]$. Mỗi hộp như thế là giao của các hộp mở $\prod_i (a_i, b_i + \frac1m)$, nên nó là một tập Borel.
:::

@fig:salg-boxes cho thấy các hình vuông nhị phân cực đại nằm trong hình tròn đơn vị mở của mặt phẳng, với các cấp từ $1$ đến $6$.

::: figure fig:salg-boxes {fig=n6-salg-boxes width=0.6}
Hình tròn đơn vị mở là hợp của các hình vuông nhị phân rời nhau. Bốn hình vuông cạnh $\frac12$ ở giữa đến trước, sau đó là các hình vuông cạnh $\frac14$, $\frac18$ và nhỏ hơn, ở gần đường tròn. Các hình vuông nhỏ dần khi đến gần đường tròn và không bao giờ chạm tới nó, và hợp đếm được của tất cả các hình vuông đó là hình tròn mở.
:::

$\mathcal{B}(\mathbb{R})$ lớn đến mức nào? Một σ-đại số có một họ sinh đếm được có không nhiều phần tử hơn $\mathbb{R}$, nhờ phép quy nạp trên các số thứ tự đếm được đã nhắc ở trên, mà ta không trình bày. Vì vậy chỉ có continuum tập Borel, trong khi $\mathbb{R}$ có nhiều tập con hơn thế (@thm:cantor-power-set). Một tập cụ thể không phải là tập Borel sẽ xuất hiện ở Chương 3.

::: check chk:salg-generated
1. Cho $X = \{1, 2, 3, 4, 5\}$, $A = \{1, 2\}$ và $B = \{2, 3\}$. Liệt kê các nguyên tử của $\{A, B\}$, và cho biết số phần tử của $\sigma(\{A, B\})$.
2. Chứng minh rằng các tập một điểm $\{x\}$, với $x \in \mathbb{R}$, sinh ra σ-đại số gồm các tập đếm được và đối đếm được của @ex:salg-examples, chứ không sinh ra $\mathcal{B}(\mathbb{R})$.
3. Chứng minh rằng $\mathcal{B}(\mathbb{R})$ được sinh bởi các nửa đường thẳng $(x, \infty)$ với $x \in \mathbb{Q}$.
:::
