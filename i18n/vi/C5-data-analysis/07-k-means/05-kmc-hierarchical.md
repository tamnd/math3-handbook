---
title: "Phân cụm phân cấp"
source: content/C5-data-analysis/07-k-means/05-kmc-hierarchical.md
source_hash: "6edcd63e"
translator: agent
reviewed_by: ""
---

k-means cần số $k$ trước khi bắt đầu, và các câu trả lời của nó với $k = 3$ và $k = 4$ không nhất thiết khớp với nhau. **Phân cụm phân cấp** dựng một họ các phân hoạch lồng nhau, mỗi $k$ một phân hoạch, trong đó mỗi phân hoạch nhận được từ phân hoạch mịn hơn kế tiếp bằng cách gộp hai cụm. Ta nghiên cứu dạng gộp. Nó bắt đầu với $n$ cụm, mỗi cụm một điểm, và gộp hai cụm gần nhau nhất, $n - 1$ lần, cho đến khi còn một cụm.

## Các tiêu chí liên kết

Để gộp hai cụm gần nhau nhất, ta cần một độ bất tương đồng $d(A, B)$ của hai cụm, dựng từ khoảng cách giữa các điểm của chúng. Viết $a = |A|$ và $b = |B|$, và $\bar a$ và $\bar b$ cho trung bình các điểm của $A$ và $B$.

::: definition def:kmc-linkage (Các tiêu chí liên kết)
Một **tiêu chí liên kết** cho độ bất tương đồng $d(A, B)$ của hai cụm khác rỗng rời nhau. Với $e_{il} = \lVert x_i - x_l \rVert$:

1. liên kết đơn: $d(A, B) = \min \{ e_{il} : i \in A, \; l \in B \}$;
2. liên kết đầy đủ: $d(A, B) = \max \{ e_{il} : i \in A, \; l \in B \}$;
3. liên kết trung bình: $d(A, B) = \frac{1}{ab} \sum_{i \in A} \sum_{l \in B} e_{il}$;
4. liên kết Ward: $d(A, B) = W(A \cup B) - W(A) - W(B)$, mức tăng của tổng bình phương trong cụm khi $A$ và $B$ gộp lại.
:::

Liên kết đơn nhìn vào cặp gần nhất, nên hai cụm gần nhau khi có một chuỗi điểm nối chúng. Liên kết đầy đủ nhìn vào cặp xa nhất, nên nó giữ đường kính của mỗi cụm nhỏ. Liên kết trung bình nằm giữa hai cách này. Liên kết Ward lấy mục tiêu của k-means và gộp hai cụm có hợp làm $W$ tăng ít nhất. Mỗi lần gộp có một độ cao, là độ bất tương đồng $d(A, B)$ của hai cụm mà nó gộp.

::: proposition prop:kmc-ward (Chi phí của một lần gộp Ward)
Cho $A$ và $B$ là hai cụm khác rỗng rời nhau. Khi đó
$$ W(A \cup B) - W(A) - W(B) = \frac{a b}{a + b} \, \lVert \bar a - \bar b \rVert^2 . $$ {#eq:kmc-ward}
:::

::: proof
Trung bình của $A \cup B$ là $m = (a \bar a + b \bar b)/(a + b)$. Áp dụng @eq:kmc-mean cho các điểm của $A$ với $c = m$, và cho các điểm của $B$, rồi cộng lại:
$$ W(A \cup B) = W(A) + W(B) + a \lVert \bar a - m \rVert^2 + b \lVert \bar b - m \rVert^2 . $$
Ở đây $\bar a - m = \frac{b}{a + b} (\bar a - \bar b)$ và $\bar b - m = -\frac{a}{a + b} (\bar a - \bar b)$. Vậy hai số hạng cuối bằng $\frac{a b^2 + b a^2}{(a + b)^2} \lVert \bar a - \bar b \rVert^2 = \frac{ab}{a + b} \lVert \bar a - \bar b \rVert^2$.
:::

Vậy liên kết Ward chỉ cần các kích thước và các trung bình. Với hai điểm, nó bằng $\frac12 e_{il}^2$. Nói chung, thừa số $ab/(a + b)$ nằm giữa $\frac12 \min(a, b)$ và $\min(a, b)$, nên một cụm lớn phải trả nhiều hơn một cụm nhỏ để gộp ở cùng một khoảng cách. Độ cao của mọi lần gộp cộng lại bằng $W$ của một cụm duy nhất, tức tổng $T$ của @eq:kmc-total.

## Công thức cập nhật Lance-Williams

Sau một lần gộp, chương trình cần độ bất tương đồng của cụm mới tới mọi cụm khác. Lance và Williams nhận thấy rằng các liên kết thông dụng cho nó từ ba giá trị cũ [@lance1967].

::: theorem thm:kmc-lance-williams (Công thức cập nhật Lance-Williams)
Cho $A$, $B$ và $C$ là các cụm khác rỗng rời nhau với $a$, $b$ và $c$ điểm. Với mỗi liên kết của @def:kmc-linkage,
$$ d(A \cup B, C) = \alpha_A \, d(A, C) + \alpha_B \, d(B, C) + \beta \, d(A, B) + \gamma \, \lvert d(A, C) - d(B, C) \rvert , $$ {#eq:kmc-lance-williams}
với các hệ số sau. Liên kết đơn: $\alpha_A = \alpha_B = \frac12$, $\beta = 0$, $\gamma = -\frac12$. Liên kết đầy đủ: $\alpha_A = \alpha_B = \frac12$, $\beta = 0$, $\gamma = \frac12$. Liên kết trung bình: $\alpha_A = \frac{a}{a + b}$, $\alpha_B = \frac{b}{a + b}$, $\beta = \gamma = 0$. Liên kết Ward: $\alpha_A = \frac{a + c}{a + b + c}$, $\alpha_B = \frac{b + c}{a + b + c}$, $\beta = -\frac{c}{a + b + c}$, $\gamma = 0$.
:::

::: proof
Ta chứng minh trường hợp liên kết đơn và liên kết Ward, còn @exr:kmc-lance-williams yêu cầu hai trường hợp kia. Viết $s = d(A, C)$ và $t = d(B, C)$.

Liên kết đơn: các cặp giữa $A \cup B$ và $C$ là các cặp giữa $A$ và $C$ cùng với các cặp giữa $B$ và $C$. Vậy $d(A \cup B, C) = \min(s, t) = \frac12 s + \frac12 t - \frac12 \lvert s - t \rvert$.

Liên kết Ward: cho $m$ là trung bình của $A \cup B$ và $\bar c$ là trung bình của $C$. Đưa $a$ bản sao của $\bar a$ và $b$ bản sao của $\bar b$ vào @eq:kmc-mean, với trung bình $m$ và điểm $\bar c$. Cùng với phép tính trong chứng minh của @prop:kmc-ward, điều này cho
$$ a \lVert \bar a - \bar c \rVert^2 + b \lVert \bar b - \bar c \rVert^2 = \frac{ab}{a + b} \lVert \bar a - \bar b \rVert^2 + (a + b) \lVert m - \bar c \rVert^2 . $$
Theo @prop:kmc-ward, $(a + c) \, s = a c \lVert \bar a - \bar c \rVert^2$, $(b + c) \, t = b c \lVert \bar b - \bar c \rVert^2$ và $c \, d(A, B) = c \frac{ab}{a + b} \lVert \bar a - \bar b \rVert^2$. Vậy tử số của vế phải của @eq:kmc-lance-williams là
$$ (a + c) s + (b + c) t - c \, d(A, B) = c (a + b) \lVert m - \bar c \rVert^2 . $$
Chia cho $a + b + c$, ta được $\frac{(a + b) c}{a + b + c} \lVert m - \bar c \rVert^2 = d(A \cup B, C)$ theo @prop:kmc-ward.
:::

Công thức cập nhật còn cho thấy các độ cao không bao giờ giảm. Cho $A$ và $B$ là cặp có độ bất tương đồng nhỏ nhất, nên $s, t \ge d(A, B)$. Khi đó $\min(s, t)$, $\max(s, t)$ và một trung bình có trọng số của $s$ và $t$ đều ít nhất bằng $d(A, B)$. Với liên kết Ward, vế phải ít nhất bằng $\frac{(a + c) + (b + c) - c}{a + b + c} \, d(A, B) = d(A, B)$. Vậy không lần gộp nào sau đó thấp hơn lần gộp trước, và các lần gộp có thể được vẽ thành một cây có độ cao.

::: algorithm alg:kmc-agglomerative (Phân cụm gộp với công thức cập nhật Lance-Williams)
1. cho các cụm $\{1\}, \dots, \{n\}$ là hoạt động, với $d(\{i\}, \{l\}) = e_{il}$, hoặc $\frac12 e_{il}^2$ với liên kết Ward
2. với $t = 1, \dots, n - 1$:
3. | tìm hai cụm hoạt động $A$ và $B$ có $d(A, B)$ nhỏ nhất
4. | ghi lại lần gộp $A$ và $B$ ở độ cao $h_t = d(A, B)$
5. | với mỗi cụm hoạt động khác $C$: tính $d(A \cup B, C)$ theo @eq:kmc-lance-williams
6. | thay $A$ và $B$ bằng cụm hoạt động $A \cup B$
7. trả về các lần gộp và độ cao của chúng
:::

Hàm `Agglomerative` của gói `cluster` thực hiện các dòng này, và hàm `LanceWilliams` thực hiện dòng 5. Phép tìm ở dòng 3 xét mọi cặp, nên chương trình tốn $O(n^3)$ phép toán và $O(n^2)$ bộ nhớ. Với liên kết Ward, chương trình dùng một nửa bình phương khoảng cách của các điểm. Khi đó mỗi độ cao là mức tăng của $W$ theo @prop:kmc-ward, và phép kiểm thử `TestWardHeights` kiểm tra rằng các độ cao cộng lại bằng $T$.

```go file=examples/C5/cluster/hier.go region=kmc-lance-williams
switch link {
case Single:
    return 0.5*dAC + 0.5*dBC - 0.5*math.Abs(dAC-dBC)
case Complete:
    return 0.5*dAC + 0.5*dBC + 0.5*math.Abs(dAC-dBC)
case Average:
    return (a*dAC + b*dBC) / (a + b)
default: // Ward, with half squared distances
    return ((a+c)*dAC + (b+c)*dBC - c*dAB) / (a + b + c)
}
```

Phân hoạch thành $k$ cụm là trạng thái sau $n - k$ lần gộp đầu tiên. Các liên kết khác nhau cho các phân hoạch khác nhau. @fig:kmc-linkage cho thấy hai dải dài và một nhóm tròn. Liên kết đơn đi theo các chuỗi điểm gần nhau dọc mỗi dải và tìm ra ba nhóm. Liên kết đầy đủ và liên kết Ward ưa các cụm gọn, nên chúng cắt ngang các dải. Chính các chuỗi này là điểm yếu của liên kết đơn khi có vài điểm nằm giữa hai nhóm. Một chuỗi các điểm đó có thể gộp hai nhóm thành một cụm, một hiệu ứng gọi là xâu chuỗi.

::: figure fig:kmc-linkage {fig=c5-kmc-linkage width=0.95}
Hai dải, mỗi dải 50 điểm, và một nhóm tròn 25 điểm, được cắt thành ba cụm bằng liên kết đơn (trên), liên kết đầy đủ (giữa) và liên kết Ward (dưới). Liên kết đơn tìm ra ba nhóm. Các chỉ số Rand hiệu chỉnh so với các nhóm là 1, 0.206 và 0.298, và 0.322 với liên kết trung bình.
:::

## Liên kết đơn và cây khung nhỏ nhất

Độ bất tương đồng liên kết đơn của hai cụm là cạnh ngắn nhất giữa chúng trong đồ thị đầy đủ trên các điểm, với các khoảng cách $e_{il}$ làm trọng số. Thuật toán Kruskal cũng thêm cạnh ngắn nhất giữa hai thành phần ở mỗi bước (@alg:kruskal). Gower và Ross nhận thấy rằng hai phương pháp là một [@gower1969].

::: theorem thm:kmc-single-mst (Gower và Ross)
Cho các khoảng cách $e_{il}$ của các cặp điểm đôi một khác nhau. Cho $e_1, \dots, e_{n-1}$ là các cạnh mà thuật toán Kruskal thêm vào trên đồ thị đầy đủ trên các điểm với các trọng số $e_{il}$, theo thứ tự đó. Chúng tạo thành một cây khung nhỏ nhất $F_{n-1}$ theo @thm:kruskal-correct. Khi đó lần gộp thứ $t$ của liên kết đơn gộp hai cụm mà $e_t$ nối, ở độ cao bằng độ dài của nó. Vậy $k$ cụm của liên kết đơn là các thành phần của $F_{n-1}$ sau khi bỏ $k - 1$ cạnh dài nhất của nó.
:::

::: proof
Thuật toán Kruskal thêm các cạnh theo thứ tự độ dài. Viết $F_t = \{e_1, \dots, e_t\}$. Ta chứng minh bằng quy nạp theo $t$ rằng sau $t$ lần gộp, các cụm của liên kết đơn là các thành phần của rừng $F_t$. Với $t = 0$, cả hai đều là các điểm đơn lẻ.

Giả sử khẳng định đúng với $t - 1$. Liên kết đơn gộp hai cụm được nối bởi cạnh ngắn nhất $e$ giữa hai thành phần khác nhau của $F_{t-1}$, ở độ cao bằng độ dài của nó. Theo cách chọn $e$, mọi cạnh ngắn hơn $e$ đều có hai đầu trong cùng một thành phần của $F_{t-1}$. Ngoài ra $e$ đến sau $e_{t-1}$: nếu không, thuật toán Kruskal đã gặp $e$ khi các thành phần còn mịn hơn, với hai đầu của nó tách nhau, và đã thêm nó. Các cạnh giữa $e_{t-1}$ và $e$ đóng các chu trình trong $F_{t-1}$, nên thuật toán loại chúng và thêm $e = e_t$. Vậy các cụm sau $t$ lần gộp là các thành phần của $F_t$.

Sau $n - k$ lần gộp, các cụm là các thành phần của $F_{n-k}$, tức cây $F_{n-1}$ bỏ đi $k - 1$ cạnh dài nhất $e_{n-k+1}, \dots, e_{n-1}$.
:::

Vậy liên kết đơn không tốn hơn một cây khung nhỏ nhất. Thuật toán Prim (@alg:prim) trên đồ thị đầy đủ tốn $O(n^2)$ phép toán, và hàm `MSTCut` dùng nó. Phép kiểm thử `TestSingleIsMSTCut` kiểm tra @thm:kmc-single-mst trên các điểm mô phỏng. @fig:kmc-mst cho thấy cây đã cắt.

::: figure fig:kmc-mst {fig=c5-kmc-mst width=0.95}
Ba mươi sáu điểm, 12 điểm quanh mỗi điểm $(0, 0)$, $(4, 0.5)$ và $(2, 3.5)$. Trái: cây khung nhỏ nhất của đồ thị đầy đủ với các khoảng cách Euclid làm trọng số. Phải: hai cạnh dài nhất, dài 2.201 và 2.019, vẽ nét đứt, và ba thành phần còn lại mang ba ký hiệu. Cạnh tiếp theo dài 0.934. Các thành phần là ba nhóm và cũng là ba cụm của liên kết đơn.
:::

## Biểu đồ cây

Một **biểu đồ cây** vẽ các lần gộp thành một cây. Các điểm là các lá ở dưới cùng. Lần gộp thứ $t$ vẽ một thanh ngang ở độ cao $h_t$ nối hai cây con mà nó gộp. Một đường ngang ở độ cao giữa $h_{n-k}$ và $h_{n-k+1}$ cắt cây thành $k$ cụm. Một khoảng trống dài theo chiều dọc giữa hai độ cao liên tiếp gợi ý một số cụm tự nhiên.

@fig:kmc-dendrogram cho thấy liên kết Ward trên 150 bông hoa diên vĩ của Fisher, bốn số đo tính bằng cm [@fisher1936; @anderson1935]. Năm độ cao cuối cùng là 7.33, 11.75, 20.48, 75.65 và 526.42. Phép cắt ở ba cụm cho bảng dưới đây.

| cụm | setosa | versicolor | virginica | kích thước |
| --- | --- | --- | --- | --- |
| 1 | 50 | 0 | 0 | 50 |
| 2 | 0 | 49 | 15 | 64 |
| 3 | 0 | 1 | 35 | 36 |

::: figure fig:kmc-dendrogram {fig=c5-kmc-dendrogram width=0.95}
Biểu đồ cây của liên kết Ward trên 150 bông hoa diên vĩ. Trục dọc là căn bậc hai của độ cao, để các lần gộp thấp vẫn nhìn thấy được. Dưới mỗi lá là ký hiệu loài của nó: setosa tô đặc, versicolor rỗng, virginica dấu chéo. Đường nét đứt cắt cây thành ba cụm, gồm 50, 64 và 36 bông. Các độ cao cộng lại bằng 681.37, tổng bình phương toàn phần.
:::

Vậy 16 bông bị xếp sai. Các liên kết khác xếp sai 48 (đơn), 24 (đầy đủ) và 14 (trung bình). Lần chạy tốt nhất trong 20 lần chạy k-means cũng xếp sai 16 bông, với $W = 78.85$. Phép cắt Ward có $W = 681.37 - 75.65 - 526.42 = 79.30$. Mỗi lần gộp của liên kết Ward là lần gộp tốt nhất ở bước của nó, nhưng một chuỗi tham lam các lần gộp tốt nhất không nhất thiết cho phân hoạch tốt nhất. Phép kiểm thử `TestIris` kiểm tra các số này.

::: check chk:kmc-hierarchical
1. Bốn điểm trên đường thẳng nằm tại 0, 1, 3 và 7. Hãy chạy liên kết đơn và liên kết đầy đủ bằng tay, và cho độ cao của các lần gộp.
2. Hai cụm có 2 và 3 điểm, với các trung bình $(0, 0)$ và $(5, 0)$. Hãy tìm độ bất tương đồng Ward.
3. Theo @thm:kmc-single-mst, độ cao lớn nhất trong biểu đồ cây của liên kết đơn là gì?
:::
