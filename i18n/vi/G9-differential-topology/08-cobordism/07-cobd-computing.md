---
title: "Tính toán"
source: content/G9-differential-topology/08-cobordism/07-cobd-computing.md
source_hash: "e4a9927d"
translator: agent
reviewed_by: ""
---

Ký số của một dạng, độ lớn của một nhóm cobordism và lớp của một tích các không gian xạ ảnh đều dễ tính, nếu ta tính với các số chính xác. Một ký số nhận được từ các giá trị riêng dấu phẩy động chỉ là một phỏng đoán khi có một giá trị riêng ở gần $0$.

## Ký số của một dạng nguyên

Một dạng được cho bởi một ma trận đối xứng $A$ gồm các số nguyên. Một phép đổi cơ sở thay $A$ bằng $C^\top A C$, và theo luật quán tính (@thm:form-sylvester), các dấu trên đường chéo không phụ thuộc vào cách ta đưa $A$ về dạng chéo.

::: algorithm alg:cobd-signature (Ký số bằng phép khử chính xác)
*Đầu vào.* Một ma trận đối xứng $A$ gồm các số nguyên.

*Các bước.* Tính với các số hữu tỉ. Lặp lại cho đến khi ma trận rỗng hoặc bằng $0$:

1. Nếu một phần tử chéo $a_{rr}$ khác $0$, lấy nó làm phần tử trụ. Nếu đường chéo bằng $0$ và $a_{rc} \neq 0$, cộng vectơ cơ sở $c$ vào vectơ cơ sở $r$. Khi đó $a_{rr} = 2a_{rc} \neq 0$ là phần tử trụ.
2. Đếm dấu của phần tử trụ.
3. Với mỗi $i \neq r$, cộng $-a_{ir}/a_{rr}$ lần vectơ cơ sở $r$ vào vectơ cơ sở $i$. Bây giờ hàng $r$ và cột $r$ bằng $0$ ở ngoài đường chéo. Xóa hàng và cột này.

*Đầu ra.* Số các phần tử trụ dương và số các phần tử trụ âm.
:::

*Vì sao thuật toán đúng.* Mỗi bước là một phép đổi cơ sở trên $\mathbb{Q}$, được thực hiện trên các hàng và trên các cột. Cuối cùng, ma trận có dạng chéo với các phần tử trụ và các số không. Với một ma trận có $n$ hàng, các bước trên hàng cần khoảng $n^3/3$ phép nhân. Chương trình cũng thực hiện các bước trên cột, nên nó cần khoảng $2n^3/3$ phép nhân. Các tử số và mẫu số bị chặn bởi các định thức con của $A$, nên chúng giữ độ lớn vừa phải.

```go file=examples/G9/cobordism/signature.go region=signature
// Signature returns the numbers of positive and of negative squares of the
// quadratic form with the symmetric matrix a. Their sum is the rank.
func Signature(a [][]int64) (pos, neg int, err error) {
    q, err := rational(a)
    if err != nil {
        return 0, 0, err
    }
    for len(q) > 0 {
        r, c := pivot(q)
        if r < 0 {
            return pos, neg, nil
        }
        if r != c {
            add(q, r, c, big.NewRat(1, 1))
        }
        p := q[r][r]
        if p.Sign() > 0 {
            pos++
        } else {
            neg++
        }
        for i := range q {
            if i != r {
                m := new(big.Rat).Quo(q[i][r], p)
                add(q, i, r, m.Neg(m))
            }
        }
        q = remove(q, r)
    }
    return pos, neg, nil
}

// pivot returns the place of a diagonal entry that is not 0. If there is
// none, it returns the place of another entry that is not 0, or -1, -1.
func pivot(q [][]*big.Rat) (r, c int) {
    r, c = -1, -1
    for i := range q {
        if q[i][i].Sign() != 0 {
            return i, i
        }
        for j := range i {
            if q[i][j].Sign() != 0 {
                r, c = i, j
            }
        }
    }
    return r, c
}

// add replaces the basis vector i by itself plus m times the basis vector j:
// first in the rows, then in the columns.
func add(q [][]*big.Rat, i, j int, m *big.Rat) {
    for k := range q {
        q[i][k] = new(big.Rat).Add(q[i][k], new(big.Rat).Mul(m, q[j][k]))
    }
    for k := range q {
        q[k][i] = new(big.Rat).Add(q[k][i], new(big.Rat).Mul(m, q[k][j]))
    }
}
```

::: example ex:cobd-signature (Ba dạng nhỏ)
Với $\begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix}$, đường chéo bằng $0$. Bước 1 cộng vectơ thứ hai vào vectơ thứ nhất và cho $\begin{pmatrix} 2 & 1 \\ 1 & 0 \end{pmatrix}$. Các phần tử trụ là $2$ và $-\tfrac12$, nên ký số bằng $0$. Với
$$ A = \begin{pmatrix} 0 & 1 & 2 \\ 1 & 0 & 3 \\ 2 & 3 & 1 \end{pmatrix} $$
phần tử trụ đầu tiên là $1$, ở góc dưới. Phần còn lại là $\begin{pmatrix} -4 & -5 \\ -5 & -9 \end{pmatrix}$ với các phần tử trụ $-4$ và $-\tfrac{11}{4}$. Ký số là $-1$. Định thức là tích $1 \cdot (-4) \cdot (-\tfrac{11}{4}) = 11$, và đây là một phép kiểm tra. Với ma trận $E_8$ của @ex:hndl-e8, cả tám phần tử trụ đều dương và ký số bằng $8$.
:::

Các phần kiểm thử của chương trình đổi cơ sở của 300 dạng ngẫu nhiên bằng các phép trượt nguyên, và ký số không thay đổi. Chúng cũng kiểm tra các tích và các tổng của @thm:cobd-signature với 100 cặp dạng.

## Các nhóm này lớn đến mức nào?

Theo @thm:cobd-ring, một cơ sở của $\mathfrak{N}_n$ là tập các đơn thức bậc $n$ theo các $x_i$. Một đơn thức như vậy là một phân hoạch của $n$ thành các phần không có dạng $2^j - 1$. Hạng của $\Omega_{4k}$ là số $p(k)$ của tất cả các phân hoạch của $k$. Các hàm sinh là
$$ \sum_n \dim \mathfrak{N}_n \, t^n = \prod_{i \neq 2^j - 1} \frac{1}{1 - t^i} , \qquad \sum_k \operatorname{rank} \Omega_{4k} \, t^k = \prod_{i \geq 1} \frac{1}{1 - t^i} . $$ {#eq:cobd-ranks}

::: algorithm alg:cobd-ranks (Đếm các đơn thức)
*Đầu vào.* Một số $n$ và danh sách bậc của các phần tử sinh.

*Các bước.* Bắt đầu với danh sách $c = (1, 0, 0, \dots, 0)$ có độ dài $n + 1$. Với mỗi bậc $d$ và với $m = d, d + 1, \dots, n$, theo thứ tự này, thay $c_m$ bằng $c_m + c_{m-d}$.

*Đầu ra.* Phần tử $c_m$ là số các đơn thức bậc $m$, với $m \leq n$.
:::

*Vì sao thuật toán đúng.* Vòng lặp trong nhân chuỗi lũy thừa $\sum c_m t^m$ với $1/(1 - t^d)$: danh sách mới $c'$ có $c'_m - c'_{m-d} = c_m$.

```go file=examples/G9/cobordism/rings.go region=ranks
// Monomials returns, for n = 0, ..., top, the number of monomials of degree n
// in generators that have the degrees in the list, one for each degree.
func Monomials(top int, degrees []int) []*big.Int {
    count := make([]*big.Int, top+1)
    for n := range count {
        count[n] = new(big.Int)
    }
    count[0].SetInt64(1)
    for _, d := range degrees {
        for n := d; n <= top; n++ {
            count[n].Add(count[n], count[n-d])
        }
    }
    return count
}
```

Bảng sau cho thấy kết quả, và @fig:cobd-ranks vẽ nó. Các nhóm có số chiều lẻ thì nhỏ, vì phần tử sinh đầu tiên có bậc lẻ là $x_5$.

| $n$ | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| $\dim \mathfrak{N}_n$ | 1 | 0 | 1 | 0 | 2 | 1 | 3 | 1 | 5 | 3 | 8 | 5 | 12 |
| $\operatorname{rank} \Omega_n$ | 1 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 2 | 0 | 0 | 0 | 3 |

::: figure fig:cobd-ranks {fig=g9-cobd-ranks width=0.9}
Số chiều của $\mathfrak{N}_n$ trên $\mathbb{F}_2$ với $n \leq 12$. Các cột ứng với $n$ lẻ được vẽ bằng màu thứ hai.
:::

Với $n = 6$, ba đơn thức là $x_6$, $x_4x_2$ và $x_2^3$. Trong số chiều $100$ đã có 2665125 đơn thức, và $\Omega_{100}$ có hạng $p(25) = 1958$.

## Các tổ hợp của các không gian xạ ảnh

Một tích của các không gian xạ ảnh phức là một phần tử của $\Omega_*$. Nếu một nhân tử là $\mathbb{C}P^m$ với $m$ lẻ thì nhân tử này có số chiều $4j + 2$, nên nó có cấp hữu hạn, và tích bằng $0$ modulo xoắn. Các tích khác là các đơn thức theo các phần tử sinh $[\mathbb{C}P^{2k}]$ của $\Omega_* \otimes \mathbb{Q}$. Vậy để so sánh hai tổng, ta sắp xếp các nhân tử và gom các hệ số lại.

```go file=examples/G9/cobordism/rings.go region=combination
// Term is an integer times a product of complex projective spaces. The list
// Factors has the complex dimensions of the factors.
type Term struct {
    Coeff   int64
    Factors []int
}

// Class returns the class of a sum of terms in the ring of Omega modulo
// torsion, as the coefficients of the monomials in the classes of CP^2, CP^4,
// and so on. The key of a monomial has one byte for each factor, in order.
func Class(sum []Term) map[string]int64 {
    class := map[string]int64{}
    for _, t := range sum {
        var key []byte
        torsion := false
        for _, m := range t.Factors {
            torsion = torsion || m%2 != 0
            if m > 0 {
                key = append(key, byte(m))
            }
        }
        if torsion {
            continue
        }
        sort.Slice(key, func(i, j int) bool { return key[i] < key[j] })
        class[string(key)] += t.Coeff
        if class[string(key)] == 0 {
            delete(class, string(key))
        }
    }
    return class
}
```

Với $\mathbb{C}P^2 \times \mathbb{C}P^2 - \mathbb{C}P^4$, câu trả lời có hai hệ số, $1$ và $-1$. Ký số bằng $0$, nhưng lớp thì khác $0$. Kết luận này dựa trên @thm:cobd-ring, một định lý mà ta không chứng minh, còn các số Pontryagin cho thấy trực tiếp kết luận đó.

::: example ex:cobd-hp2 (Lớp của mặt phẳng quaternion)
Các lớp Pontryagin của $\mathbb{C}P^m$ là các hệ số của $(1 + a^2)^{m+1}$, trong đó $a$ sinh ra $H^2$ [@milnorstasheff1974, Mục 15]. Với một tích, ta nhân các biểu thức này. Từ đó ta được hai hàng đầu của bảng. Hàng thứ ba là mặt phẳng quaternion $\mathbb{H}P^2$, với $p_1 = 2u$ và $p_2 = 7u^2$, trong đó $u \in H^4$ là một phần tử sinh [@milnorstasheff1974, Mục 20].

| $M$ | $p_1^2$ | $p_2$ | $\frac{1}{45}(7p_2 - p_1^2)$ | $\sigma$ | $\chi$ |
|---|---|---|---|---|---|
| $\mathbb{C}P^2 \times \mathbb{C}P^2$ | 18 | 9 | 1 | 1 | 9 |
| $\mathbb{C}P^4$ | 25 | 10 | 1 | 1 | 5 |
| $\mathbb{H}P^2$ | 4 | 7 | 1 | 1 | 3 |

Định thức $18 \cdot 10 - 9 \cdot 25 = -45$ khác $0$, nên hai lớp đầu tiên độc lập với nhau. Chúng là một cơ sở của $\Omega_8 \otimes \mathbb{Q}$, không gian này có số chiều $2$. Bây giờ giải $18x + 25y = 4$ và $9x + 10y = 7$. Nghiệm là $x = 3$, $y = -2$, nên
$$ [\mathbb{H}P^2] = 3 [\mathbb{C}P^2 \times \mathbb{C}P^2] - 2 [\mathbb{C}P^4] \quad \text{trong } \Omega_8 \otimes \mathbb{Q} . $$ {#eq:cobd-hp2}
Các ký số khớp với nhau: $1 = 3 - 2$. Vậy một bội của 8-đa tạp $\mathbb{H}P^2 \sqcup 2\,\mathbb{C}P^4 \sqcup 3\,(-\mathbb{C}P^2 \times \mathbb{C}P^2)$ là biên của một 9-đa tạp compact có định hướng. Không ai phải vẽ nó ra.
:::

::: check chk:cobd-computing
1. Hãy tìm ký số của $\begin{pmatrix} 0 & 1 & 0 \\ 1 & 0 & 1 \\ 0 & 1 & 0 \end{pmatrix}$ bằng @alg:cobd-signature. Dạng này có không suy biến không?
2. Hãy liệt kê các đơn thức tạo thành một cơ sở của $\mathfrak{N}_8$.
3. Tích $\mathbb{C}P^1 \times \mathbb{C}P^3$ có bằng không trong $\Omega_8 \otimes \mathbb{Q}$ không? Hãy đưa ra một lý do trực tiếp cho thấy nó bằng không ngay cả trong $\Omega_8$.
:::
