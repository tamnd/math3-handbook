---
title: "Thuật toán Lloyd"
source: content/C5-data-analysis/07-k-means/03-kmc-lloyd.md
source_hash: "a6d8ebf7"
translator: agent
reviewed_by: ""
---

@sec:kmc-problem đã tách bài toán k-means thành hai nửa dễ. Phương pháp lâu đời nhất cho bài toán đầy đủ lần lượt xử lý hai nửa đó.

::: definition def:kmc-lloyd (Thuật toán Lloyd)
**Thuật toán Lloyd** bắt đầu từ các tâm $M = (m_1, \dots, m_k)$ và lặp lại hai bước. Bước gán đặt mỗi điểm vào cụm của một tâm gần nhất. Một điểm giữ nhãn cũ khi tâm cũ của nó nằm trong số các tâm gần nhất, và nếu không thì nó nhận chỉ số nhỏ nhất của một tâm gần nhất. Bước cập nhật dời mỗi tâm về trung bình của cụm của nó, và tâm của một cụm rỗng đứng yên. Thuật toán dừng khi một bước gán không đổi nhãn nào.
:::

Quy tắc khi hòa quan trọng cho chứng minh dưới đây: một điểm chỉ đổi cụm khi một tâm khác gần hơn thực sự. Tâm của một cụm rỗng đứng yên, nên nó có thể giành lại điểm ở một bước sau.

::: algorithm alg:kmc-lloyd (Thuật toán Lloyd)
1. $\ell \leftarrow$ các nhãn của phân hoạch Voronoi của các điểm theo $M$ (@def:kmc-voronoi)
2. lặp lại:
3. | với $j = 1, \dots, k$: nếu $C_j = \{ i : \ell_i = j \}$ khác rỗng, $m_j \leftarrow \bar x_{C_j}$
4. | $\ell'_i \leftarrow$ nhãn của một tâm gần nhất của $x_i$, với $\ell'_i = \ell_i$ khi $m_{\ell_i}$ nằm trong số các tâm gần nhất
5. | nếu $\ell' = \ell$: trả về $\ell$ và $M$
6. | $\ell \leftarrow \ell'$
:::

Mỗi bước tốn $O(nkp)$ phép toán, cho $nk$ khoảng cách trong bước gán. Hàm `Lloyd` của gói `cluster` thực hiện các dòng 1 đến 6. Nó ghi lại hàm mục tiêu sau mỗi bước cập nhật, và nó dừng sau một số bước cho trước nếu các nhãn vẫn còn thay đổi.

```go file=examples/C5/cluster/kmeans.go region=kmc-lloyd
M = M0
lab = Assign(X, M, nil)
for t := 1; t <= iters; t++ {
    M = Means(X, lab, M) // the update step
    trace = append(trace, WCSS(X, lab, M))
    next := Assign(X, M, lab) // the assignment step, which keeps a label on a tie
    same := true
    for i := range lab {
        if next[i] != lab[i] {
            same = false
        }
    }
    if same {
        return lab, M, trace, t
    }
    lab = next
}
```

@fig:kmc-lloyd chạy thuật toán trên 90 điểm mô phỏng thành ba nhóm tròn, từ một điểm khởi đầu kém với cả ba tâm ở bên trái.

::: figure fig:kmc-lloyd {fig=c5-kmc-lloyd width=0.95}
Bốn bước của thuật toán Lloyd trên 90 điểm, 30 điểm quanh mỗi điểm $(0, 0)$, $(4, 0)$ và $(2, 3.4)$, từ các tâm $(-1, -1)$, $(-1, 0)$ và $(-1, 1)$. Khung $t$ cho thấy các cụm sau bước gán $t$, và một mũi tên đi từ mỗi tâm trước bước cập nhật (rỗng) đến trung bình của cụm của nó sau bước đó (đặc). Hàm mục tiêu sau bước cập nhật giảm từ 294.04 xuống 89.22, 65.93 và 64.14. Bước gán thứ tư không đổi nhãn nào, và các cụm cuối cùng là ba nhóm.
:::

## Thuật toán dừng

::: theorem thm:kmc-lloyd-terminates (Thuật toán Lloyd dừng tại một cực tiểu địa phương)
Chạy @alg:kmc-lloyd từ các tâm bất kỳ, và gọi $W^t = W(\mathcal{C}^t, M^t)$ là hàm mục tiêu sau bước cập nhật $t$.

1. $W^{t+1} \le W^t$ với mọi $t$, và $W^{t+1} < W^t$ khi bước gán giữa chúng đổi một nhãn.
2. Thuật toán dừng sau nhiều nhất $k^n$ bước, tại một phân hoạch mà không bước nào làm thay đổi.
3. Gọi $M$ là các tâm cuối cùng. Nếu không điểm nào có hai tâm gần nhất trong $M$, thì $M$ là một cực tiểu địa phương của $\varphi$ trong @eq:kmc-phi, theo nghĩa của @def:local-minimum với khoảng cách $\max_j \lVert m'_j - m_j \rVert$ thay cho $\lvert x - c \rvert$. Nếu thêm nữa không cụm nào rỗng, thì $\varphi(M') > \varphi(M)$ với mọi $M' \ne M$ gần $M$.
:::

::: proof
Gọi $\ell^t$ là các nhãn được dùng ở bước cập nhật $t$, và $\mathcal{C}^t$ là phân hoạch của chúng. Bước cập nhật đặt trung bình của mỗi cụm khác rỗng của $\mathcal{C}^t$ vào $M^t$, nên $W^t = W(\mathcal{C}^t)$. Các tâm của các cụm rỗng không đóng góp gì vào $W(\mathcal{C}^t, M^t)$.

Bước gán tiếp theo so sánh các số hạng của từng điểm. Một điểm giữ nhãn thì giữ số hạng của nó. Một điểm đổi nhãn thì chuyển sang một tâm gần hơn thực sự, theo quy tắc khi hòa. Vậy $W(\mathcal{C}^{t+1}, M^t) \le W^t$, với bất đẳng thức chặt nếu một nhãn thay đổi. Bước cập nhật tiếp theo thay các tâm bằng các trung bình, và @prop:kmc-mean, áp dụng cho từng cụm, cho $W^{t+1} = W(\mathcal{C}^{t+1}) \le W(\mathcal{C}^{t+1}, M^t)$. Gộp lại, ta chứng minh được phần 1.

Với phần 2, giả sử các nhãn thay đổi ở mỗi bước $1, \dots, t$. Theo phần 1, các giá trị $W(\mathcal{C}^1) > W(\mathcal{C}^2) > \dots$ giảm thực sự, nên không cách gán nhãn nào xuất hiện hai lần. Có $k^n$ cách gán nhãn, nên $t \le k^n$, và thuật toán dừng. Khi dừng, bước gán trả lại đúng các nhãn cũ, và một bước cập nhật với các nhãn này cho cùng các trung bình. Vậy không bước nào làm thay đổi phân hoạch.

Với phần 3, gọi $\mathcal{C}$ là phân hoạch cuối cùng. Mỗi điểm nằm trong cụm của một tâm gần nhất, và theo giả thiết tâm này là tâm gần nhất duy nhất. Gọi $\delta > 0$ là khoảng chênh nhỏ nhất, trên mọi điểm, giữa khoảng cách đến tâm gần thứ hai và khoảng cách đến tâm gần nhất. Cho $M'$ có $\lVert m'_j - m_j \rVert < \delta / 2$ với mỗi $j$. Theo bất đẳng thức tam giác, mỗi khoảng cách thay đổi ít hơn $\delta / 2$, nên mỗi điểm vẫn có $m'_{\ell_i}$ là tâm gần nhất duy nhất trong $M'$. Vậy $\varphi(M') = W(\mathcal{C}, M')$. Mỗi cụm khác rỗng có trung bình của nó trong $M$, và @prop:kmc-mean cho
$$ \varphi(M') = W(\mathcal{C}) + \sum_{j : C_j \ne \emptyset} |C_j| \, \lVert m'_j - m_j \rVert^2 \ge W(\mathcal{C}) = \varphi(M) . $$
Nếu không cụm nào rỗng, tổng này dương khi $M' \ne M$.
:::

Cận $k^n$ lớn hơn rất nhiều so với thực tế. Trên @fig:kmc-lloyd, thuật toán dừng sau bốn bước. Phép kiểm thử `TestLloydNeverIncreases` kiểm tra phần 1 trên các con chim cánh cụt và trên dữ liệu mô phỏng.

Định lý không nói gì về chất lượng của điểm dừng. Phân hoạch cuối cùng là một điểm bất động của hai bước: mỗi cụm nằm trong ô Voronoi của trung bình của chính nó. Nhiều phân hoạch có tính chất này. Phần 3 cần giả thiết của nó. Một điểm cách đều hai tâm có thể được chuyển sang tâm kia mà không tốn chi phí, và khi đó một dịch chuyển nhỏ của tâm đó làm giảm $\varphi$ (@exr:kmc-lloyd-ties).

## Cực tiểu địa phương xấu và khởi động lại

@fig:kmc-local-min cho thấy một điểm bất động nằm xa phân hoạch tốt nhất. Sau một bước, hai nhóm bên phải tạo thành một cụm, với trung bình nằm trong khoảng trống giữa chúng. Mỗi điểm của các nhóm bên phải gần trung bình này hơn mọi tâm khác, nên không bước gán nào dời nó đi. Hai tâm trong nhóm dưới bên trái chia nhau nhóm đó, và không bước nào kéo tâm nào trong hai tâm đó ra xa.

::: figure fig:kmc-local-min {fig=c5-kmc-local-min width=0.95}
Thuật toán Lloyd trên 100 điểm, 25 điểm quanh mỗi góc của hình chữ nhật có các góc $(0, 0)$ và $(6, 5)$. Trái: từ điểm khởi đầu $(0, -0.5)$, $(0, 0.5)$, $(0, 5)$, $(6, 2.5)$, thuật toán dừng sau một bước tại $W = 377.35$. Hai tâm chia nhóm dưới bên trái, và một cụm chứa cả hai nhóm bên phải (các hình vuông xám). Phải: mỗi nhóm một cụm, với $W = 76.67$, giá trị nhỏ nhất mà các lần chạy tìm được. Các chấm lớn là các tâm cuối cùng.
:::

Cách chữa là bắt đầu lại. Từ 200 lần khởi đầu tại $k$ điểm phân biệt chọn đều từ dữ liệu, 133 lần chạy đạt được bốn nhóm, với $W = 76.67$. 67 lần còn lại dừng trong khoảng từ 364.21 đến 529.88. Hàm `KMeans` chạy thuật toán từ nhiều điểm khởi đầu và giữ lần chạy có $W$ nhỏ nhất. Nếu mỗi lần chạy thất bại với xác suất $67/200$, độc lập với nhau, thì cả mười lần chạy đều thất bại với xác suất $(67/200)^{10} \approx 1.8 \cdot 10^{-5}$. Phép kiểm thử `TestLloydRuns` kiểm tra các số đếm này và các con số của @fig:kmc-lloyd.

Khởi động lại có hiệu quả khi một lần chạy tốt là phổ biến. Với nhiều cụm có kích thước khác nhau, một cách khởi đầu chọn đều thường đặt hai tâm vào một nhóm lớn và không tâm nào vào một nhóm nhỏ, và khi đó phần lớn các lần chạy thất bại. @sec:kmc-plusplus chọn điểm khởi đầu cẩn thận hơn.

::: check chk:kmc-lloyd
1. Chạy bằng tay một bước gán và một bước cập nhật cho các điểm 0, 1, 4 và 6 trên đường thẳng, từ các tâm 0 và 1.
2. Vì sao chứng minh của @thm:kmc-lloyd-terminates cần quy tắc rằng một điểm giữ nhãn của nó khi hòa?
3. Một lần chạy thuật toán Lloyd dừng với một cụm rỗng. Các tâm cuối cùng của nó có thể là một cực tiểu địa phương chặt của $\varphi$ không?
:::
