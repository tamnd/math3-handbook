---
title: Hoán vị
source: content/A3-groups/01-symmetries/05-grp-permutations.md
source_hash: "cd302cd0"
translator: agent
reviewed_by: ""
---

Mỗi phép đối xứng của hình vuông di chuyển bốn đỉnh giữa bốn vị trí, nên nó cho một cách sắp xếp lại các số 1 đến 4. Các cách sắp xếp lại một tập có nghĩa mà không cần hình nào cả. Chúng tạo thành các nhóm đối xứng. Các nhóm hoán vị là những nhóm đầu tiên được nghiên cứu, trong lý thuyết phương trình.

## Nhóm đối xứng của một tập

::: definition def:grp-symmetric-group (Nhóm đối xứng)
Cho $X$ là một tập. **Nhóm đối xứng** $S_X$ là tập mọi [[bijective|song ánh]] $X \to X$, với phép hợp là phép toán. Các phần tử của nó là các [hoán vị]{.idx} của $X$. Với $X = \{1, 2, \dots, n\}$ ta viết $S_n$.
:::

::: lean def:grp-symmetric-group
:::

Đây là một nhóm. Hợp của hai song ánh là một song ánh (@cor:fun-comp-bijective), và phép hợp có tính kết hợp (@prop:fun-comp-assoc). [[identity-function|Ánh xạ đồng nhất]] của $X$ là phần tử đơn vị của nhóm. Mỗi song ánh có một [[inverse-function|hàm ngược]], và hàm ngược đó là một song ánh (@thm:bijective-iff-inverse). Như với các phép đối xứng, tích $\sigma\tau$ là $\sigma \circ \tau$: trước hết $\tau$, rồi đến $\sigma$.

::: proposition prop:grp-symmetric-order (Cấp của $S_n$)
Nhóm $S_n$ có $n!$ phần tử.
:::

::: proof
Một hoán vị $\sigma$ của $\{1, \dots, n\}$ được xác định bởi danh sách $\sigma(1), \sigma(2), \dots, \sigma(n)$ gồm các số phân biệt. Có $n$ lựa chọn cho $\sigma(1)$, rồi $n - 1$ cho $\sigma(2)$, vì nó phải khác $\sigma(1)$, và cứ thế xuống đến $1$ lựa chọn cho $\sigma(n)$. Vậy có $n(n - 1) \cdots 1 = n!$ hoán vị.
:::

::: lean prop:grp-symmetric-order
:::

Cấp tăng rất nhanh: $|S_3| = 6$, $|S_4| = 24$, $|S_5| = 120$, và $|S_{10}| = 3\,628\,800$.

## Ký hiệu hai dòng và tích

Ta viết một hoán vị $\sigma$ của $\{1, \dots, n\}$ với các số $1, \dots, n$ ở dòng trên và ảnh của chúng ở bên dưới:
$$ \sigma = \begin{pmatrix} 1 & 2 & 3 & 4 & 5 \\ 3 & 4 & 5 & 2 & 1 \end{pmatrix} $$
gửi $1$ tới $3$, $2$ tới $4$, $3$ tới $5$, $4$ tới $2$ và $5$ tới $1$. Đây là [ký hiệu hai dòng]{.idx}. Khung bên trái của @fig:grp-permutation-arrows vẽ $\sigma$ dưới dạng các mũi tên từ dòng trên xuống dòng dưới. Nghịch đảo $\sigma^{-1}$ đảo ngược các mũi tên: đổi chỗ hai dòng và sắp xếp các cột theo dòng trên mới.

Để nhân, hãy theo dõi mỗi số qua các thừa số từ phải sang trái. Cho
$$ \tau = \begin{pmatrix} 1 & 2 & 3 & 4 & 5 \\ 2 & 1 & 3 & 5 & 4 \end{pmatrix} . $$
Khi đó $\sigma\tau$ gửi $1$ tới $\sigma(\tau(1)) = \sigma(2) = 4$, và tương tự $2 \mapsto 3$, $3 \mapsto 5$, $4 \mapsto 1$, $5 \mapsto 2$. Tích kia $\tau\sigma$ gửi $1$ tới $\tau(3) = 3$. Vậy $\sigma\tau \neq \tau\sigma$.

## Cái nhìn đầu tiên về chu trình

Bắt đầu tại một số và đi theo các mũi tên của $\sigma$: $1 \mapsto 3 \mapsto 5 \mapsto 1$. Đường đi trở về điểm xuất phát, vì $X$ hữu hạn và $\sigma$ là đơn ánh. Các số $2$ và $4$ tạo thành một vòng thứ hai, $2 \mapsto 4 \mapsto 2$. Ta viết
$$ \sigma = (1\ 3\ 5)(2\ 4) . $$
Ký hiệu $(a_1\ a_2\ \dots\ a_k)$ với các $a_i$ phân biệt là [chu trình]{.idx} gửi $a_1$ tới $a_2$, $a_2$ tới $a_3$, và cứ thế, gửi $a_k$ trở lại $a_1$, và giữ cố định mọi số khác. Độ dài của nó là $k$. Một chu trình độ dài 2 là một [chuyển vị]{.idx}. Khung bên phải của @fig:grp-permutation-arrows vẽ hai chu trình của $\sigma$.

::: figure fig:grp-permutation-arrows {fig=a3-grp-permutation-arrows width=0.95}
Hoán vị $\sigma$ có dòng dưới là $3\ 4\ 5\ 2\ 1$. Bên trái: một mũi tên từ mỗi số tới ảnh của nó. Bên phải: cùng các mũi tên đó xếp thành các vòng, tức các chu trình $(1\ 3\ 5)$ và $(2\ 4)$.
:::

Cùng cách đi đó dùng được cho mọi hoán vị của một tập hữu hạn. Bắt đầu tại số nhỏ nhất, đi theo các mũi tên cho đến khi trở về, và viết ra chu trình. Sau đó lại bắt đầu tại số nhỏ nhất chưa được dùng. Các chu trình tìm được theo cách này là [rời nhau]{.idx}: không số nào nằm trong hai chu trình. Các điểm bất động là các chu trình độ dài 1, và ta bỏ chúng đi. Vậy mọi hoán vị của một tập hữu hạn là một tích các chu trình rời nhau. Chương 6 chứng minh rằng tích này là duy nhất nếu không kể thứ tự các chu trình, và rằng các chu trình rời nhau giao hoán với nhau.

Một chu trình có thể được viết bắt đầu từ bất kỳ số nào của nó: $(1\ 3\ 5) = (3\ 5\ 1) = (5\ 1\ 3)$. Các chu trình không rời nhau cũng nhân được với nhau, từ phải sang trái. Chẳng hạn, trong $S_3$,
$$ (1\ 2)(2\ 3) = (1\ 2\ 3), \qquad (2\ 3)(1\ 2) = (1\ 3\ 2) . $$
Trong tích thứ nhất, $1$ được $(2\ 3)$ giữ cố định rồi được $(1\ 2)$ gửi tới $2$; $2$ đi tới $3$ rồi giữ nguyên; $3$ đi tới $2$ rồi tới $1$. Hai tích khác nhau, nên $S_3$ không abel. $S_n$ cũng không abel với mọi $n \geq 3$, vì cùng hai chuyển vị đó nằm trong nó.

::: pitfall pit:grp-left-to-right
Một số sách và chương trình nhân các hoán vị từ trái sang phải: với họ, $\sigma\tau$ có nghĩa là trước hết $\sigma$, rồi đến $\tau$. Hệ đại số máy tính GAP làm như vậy. Để chuyển một tích $\sigma_1 \sigma_2 \cdots \sigma_k$ từ thứ tự đó sang thứ tự của ta, hãy đảo ngược các thừa số: nó là $\sigma_k \cdots \sigma_2 \sigma_1$ của ta. Ký hiệu chu trình của một hoán vị đơn lẻ là như nhau theo cả hai thứ tự. Nghịch đảo và cấp của một phần tử (@sec:grp-order) cũng không thay đổi.
:::

## Hoán vị trong một chương trình

Gói `examples/A3/perm` lưu một hoán vị của các điểm $0, 1, \dots, n - 1$ dưới dạng một lát cắt `p` với `p[i]` là ảnh của `i`. Các phương thức của nó in và đọc ký hiệu chu trình với các điểm $1, \dots, n$, như trong sách. Tích tuân theo quy tắc từ phải sang trái:

```go file=examples/A3/perm/perm.go region=compose
r := make(Perm, len(p))
for i := range q {
    r[i] = p[q[i]] // i goes to q[i], and then to p[q[i]]
}
```

Chẳng hạn, `perm.MustParse("(1 2)(2 3)", 3).String()` trả về `(1 2 3)`. Gói này cũng có nghịch đảo, các chu trình, cấp (@alg:grp-order trong mục sau) và dấu của A1 (@def:permutation-sign).

## Phép đối xứng như hoán vị

Một phép đối xứng $g$ của một đa giác đều $n$ cạnh hoán vị các đỉnh của nó, và theo @thm:grp-dihedral-elements nó được xác định bởi hoán vị đó. Vậy ta có thể xem $D_n$ như một tập gồm $2n$ hoán vị trong $S_n$. Với cách đánh số của @fig:grp-opening, hình vuông cho
$$ r = (1\ 2\ 3\ 4), \qquad s = (2\ 4), \qquad rs = (1\ 2)(3\ 4), \qquad r^2 = (1\ 3)(2\ 4) . $$
Với tam giác, cả $3! = 6$ hoán vị của các đỉnh đều là phép đối xứng, nên $D_3$ và $S_3$ là cùng một nhóm với những tên khác nhau cho các phần tử. Với hình vuông, chỉ $8$ trong $24$ hoán vị của các đỉnh là phép đối xứng. Hoán vị $(1\ 2)$ không phải là phép đối xứng: nó sẽ đổi chỗ hai đỉnh kề nhau và giữ nguyên hai đỉnh còn lại, và các đỉnh 1 và 3 sẽ trở thành kề nhau.

## Một nhóm từ một vài hoán vị

Hai hoán vị $r = (1\ 2\ 3\ 4)$ và $s = (2\ 4)$ cho cả tám phép đối xứng của hình vuông dưới dạng tích: $e$, $r$, $r^2$, $r^3$, $s$, $rs$, $r^2 s$, $r^3 s$. Một chương trình có thể tìm mọi tích của một vài hoán vị cho trước mà không cần biết trước đáp án. Nó bắt đầu từ $e$ và nhân mỗi phần tử đã tìm được với mỗi hoán vị cho trước, cho đến khi không có tích nào mới.

::: algorithm alg:grp-closure (Mọi tích của một số hoán vị)
1. đặt $e$ vào một danh sách $L$
2. trong khi còn một phần tử $x$ của $L$ chưa được xử lý
3. | với mỗi hoán vị cho trước $g$, tính $gx$, và thêm nó vào cuối $L$ nếu nó chưa có trong $L$
4. | đánh dấu $x$ là đã xử lý
5. trả về $L$
:::

```go file=examples/A3/cayley/cayley.go region=closure
for next := 0; next < len(g.Elems); next++ {
    x := g.Elems[next]
    for _, s := range gens {
        y := mul(s, x) // first x, then s
        if _, ok := g.Index[key(y)]; !ok {
            g.add(y)
        }
    }
}
```

Danh sách $L$ kết thúc với mọi tích của các hoán vị cho trước. Mỗi phần tử của $L$ là một tích như vậy, theo cách xây dựng. Ngược lại, một tích $g_1 g_2 \cdots g_k$ nằm trong $L$ theo quy nạp theo $k$, vì $g_2 \cdots g_k$ nằm trong $L$ và được xử lý. Nghịch đảo có sẵn mà không tốn công: một hoán vị $g$ có một cấp $m$ nào đó theo @prop:grp-finite-order, nên $g^{-1} = g^{m-1}$ là một tích các bản sao của $g$. Gói `cayley` lưu các phần tử cùng một chỉ mục, nên nó cũng viết được bảng Cayley và đếm số phần tử có mỗi cấp. @exr:grp-closure-compute dùng gói này.

## Ma trận hoán vị

Với $\sigma$ trong $S_n$, cho $M_\sigma$ là ma trận cỡ $n \times n$ với $M_\sigma \mathbf{e}_j = \mathbf{e}_{\sigma(j)}$ cho mỗi vectơ cơ sở chuẩn $\mathbf{e}_j$. Các cột của nó là các cột của $I_n$ theo một thứ tự mới, nên các hàng của nó cũng là các hàng của $I_n$ theo một thứ tự mới: nó là một ma trận hoán vị của A1 (@def:permutation-matrix). Chẳng hạn, với $\sigma = (1\ 2\ 3)$ trong $S_3$,
$$ M_\sigma = \begin{bmatrix} 0 & 0 & 1 \\ 1 & 0 & 0 \\ 0 & 1 & 0 \end{bmatrix} . $$
Tích tuân theo tích các hoán vị:
$$ M_\sigma M_\tau \mathbf{e}_j = M_\sigma \mathbf{e}_{\tau(j)} = \mathbf{e}_{\sigma(\tau(j))} = M_{\sigma\tau} \mathbf{e}_j , $$
nên $M_\sigma M_\tau = M_{\sigma\tau}$. Các hoán vị phân biệt cho các ma trận phân biệt. Vậy $n!$ ma trận hoán vị tạo thành một bản sao của $S_n$ bên trong $\mathrm{GL}_n(F)$ với mọi trường $F$. A1 đã thấy rằng $\det M_\sigma$ là dấu của $\sigma$; Chương 3 đọc điều này như một ánh xạ giữa các nhóm.

::: pitfall pit:grp-row-convention
A1 mô tả một ma trận hoán vị qua các hàng của nó: hàng $i$ của ma trận là hàng $\sigma(i)$ của $I_n$. Với quy tắc của ta, ma trận đó là $M_{\sigma^{-1}}$, không phải $M_\sigma$. Cả hai quy tắc cho cùng một tập ma trận. Chỉ có quy tắc theo cột biến tích các hoán vị thành tích các ma trận theo cùng thứ tự.
:::

::: check chk:grp-permutations
1. Tính $(1\ 2\ 3)(3\ 4)$ trong $S_4$ và viết nó thành một tích các chu trình rời nhau.
2. Viết nghịch đảo của $(1\ 3\ 5)(2\ 4)$ bằng ký hiệu chu trình.
3. Trong một chương trình nhân từ trái sang phải, tích của $(1\ 2)$ và $(2\ 3)$, theo thứ tự này, được in ra. Đó là hoán vị nào?
:::
