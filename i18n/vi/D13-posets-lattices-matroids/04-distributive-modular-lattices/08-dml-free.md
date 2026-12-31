---
title: "Ba phần tử sinh"
source: content/D13-posets-lattices-matroids/04-distributive-modular-lattices/08-dml-free.md
source_hash: "c657f29b"
translator: agent
reviewed_by: ""
---

Lấy ba phần tử $x$, $y$, $z$ của một dàn, và lập mọi phần tử mà bạn có thể viết bằng $\vee$ và $\wedge$. Có thể có bao nhiêu phần tử như vậy? Câu trả lời phụ thuộc vào các luật. Với luật phân phối, có nhiều nhất 18 phần tử, và mục này chứng minh điều đó. Với luật môđula, có nhiều nhất 28 phần tử. Khi không có luật nào ngoài các luật của @prop:dml-laws, số phần tử không bị chặn.

## Mười tám biểu thức

Trong mục này, ta viết $xy$ thay cho $x \wedge y$ và $xyz$ thay cho $x \wedge y \wedge z$, như với tích. Với một tập khác rỗng $S \subseteq \{x, y, z\}$, ta viết $\bigwedge S$ cho giao của các phần tử của nó.

::: proposition prop:dml-free-distributive (Ba phần tử sinh của một dàn phân phối) {lean="none: planned for Math3/D13/Ch04Lattices.lean, which is not written yet"}
Cho $L$ là một dàn phân phối, và cho $x, y, z \in L$. Mỗi phần tử của dàn con sinh bởi $x$, $y$, $z$ có dạng

$$ \bigvee_{S \in \mathcal{A}} \bigwedge S , $$ {#eq:dml-normal-form}

trong đó $\mathcal{A}$ là một phản xích khác rỗng gồm các tập con khác rỗng của $\{x, y, z\}$. Có 18 phản xích như vậy, nên dàn con có nhiều nhất 18 phần tử. Trong dàn các tập trên của hình lập phương $\{0, 1\}^3$, ba tập trên $X_i = \{ v : v_i = 1 \}$ sinh ra một dàn con có đúng 18 phần tử.
:::

::: proof
Kế hoạch: các phần tử @eq:dml-normal-form lập thành một dàn con, nên chúng là toàn bộ dàn con được sinh ra. Sau đó ta đếm các phản xích. Cuối cùng, các tập trên chỉ ra rằng 18 phần tử có thể đôi một khác nhau.

Gọi $T$ là tập các phần tử @eq:dml-normal-form, trong đó lúc đầu $\mathcal{A}$ là một họ khác rỗng bất kỳ gồm các tập con khác rỗng. Mỗi phần tử như vậy thuộc dàn con được sinh ra, và $T$ chứa $x$, $y$, $z$, ứng với $\mathcal{A} = \{\{x\}\}$, và tương tự với $y$, $z$. Hội của các phần tử ứng với $\mathcal{A}$ và $\mathcal{B}$ là phần tử ứng với $\mathcal{A} \cup \mathcal{B}$. Với giao, luật phân phối, dùng một lần cho mỗi hạng tử, cho

$$ \Bigl( \bigvee_{S \in \mathcal{A}} \bigwedge S \Bigr) \wedge \Bigl( \bigvee_{R \in \mathcal{B}} \bigwedge R \Bigr) = \bigvee_{S \in \mathcal{A}, \, R \in \mathcal{B}} \bigwedge (S \cup R) . $$

Vậy $T$ đóng đối với $\vee$ và $\wedge$, và nó là dàn con được sinh ra. Nếu $S \subseteq S'$ đều thuộc $\mathcal{A}$, thì $\bigwedge S' \le \bigwedge S$, và ta có thể bỏ $S'$ khỏi $\mathcal{A}$. Vậy ta có thể lấy $\mathcal{A}$ là một phản xích.

Bây giờ ta đếm các phản xích khác rỗng gồm các tập con khác rỗng của $\{x, y, z\}$, theo kích thước của các tập trong đó. Có một phản xích chứa toàn bộ tập. Chỉ với các tập kích thước 2, có $3 + 3 + 1 = 7$ phản xích, với một, hai hoặc ba tập như vậy. Chỉ với các tập kích thước 1, theo cùng cách có 7 phản xích. Với một tập kích thước 1 và một tập kích thước 2, hai tập này rời nhau, và có 3 phản xích như vậy. Không có phản xích hỗn hợp nào khác. Hai tập kích thước 1 và một tập kích thước 2 không được, và một tập kích thước 1 và hai tập kích thước 2 cũng không được. Trong cả hai trường hợp, một tập kích thước 2 sẽ chứa một tập kích thước 1. Tổng số là $1 + 7 + 7 + 3 = 18$.

Cuối cùng là các tập trên. Ta lấy $x$, $y$, $z$ là $X_1$, $X_2$, $X_3$, và ta viết $S$ như một tập con của $\{1, 2, 3\}$. Một tập $U \subseteq \{0, 1\}^3$ là một tập trên nếu $v \in U$ và $v \le w$ theo từng tọa độ kéo theo $w \in U$. Các tập trên đóng đối với phép hợp và phép giao, nên chúng lập thành một dàn con của dàn Boole các tập con của hình lập phương, và chúng là dàn phân phối. Với một tập khác rỗng $S \subseteq \{1, 2, 3\}$, giao $\bigcap_{i \in S} X_i$ là tập các $v$ với $v_i = 1$ cho mọi $i \in S$. Nó là tập trên sinh bởi vectơ $\chi_S$ có các số 1 ở các vị trí của $S$. Với một phản xích $\mathcal{A}$, các phần tử tối tiểu của hợp các tập trên này chính là các vectơ $\chi_S$ với $S \in \mathcal{A}$. Vậy các phản xích khác nhau cho các tập trên khác nhau, và 18 phần tử đôi một khác nhau.
:::

::: example ex:dml-eighteen (Mười tám biểu thức)
Sau đây là 18 phần tử, từ dưới lên trên của @fig:dml-eighteen, trong bảy tầng:

1. $xyz$;
2. $xy$, $xz$, $yz$;
3. $xy \vee xz$, $xy \vee yz$, $xz \vee yz$;
4. $x$, $y$, $z$ và $xy \vee xz \vee yz$;
5. $x \vee yz$, $y \vee xz$, $z \vee xy$;
6. $x \vee y$, $x \vee z$, $y \vee z$;
7. $x \vee y \vee z$.

Luật phân phối viết $xy \vee xz$ thành $x(y \vee z)$. Phần tử thứ tư của tầng 4 là *trung vị* $xy \vee yz \vee zx$. Trong $\mathbb{R}$, với $\max$ làm hội và $\min$ làm giao, nó là số ở giữa trong ba số. Trong $B_n$, nó là tập các điểm nằm trong ít nhất hai trong ba tập.
:::

::: figure fig:dml-eighteen {fig=d13-dml-eighteen width=0.95}
Dàn phân phối sinh bởi ba phần tử $x$, $y$, $z$, với 18 phần tử của nó trong bảy tầng. Giao $xyz$ ở dưới cùng và hội $x \vee y \vee z$ ở trên cùng. Trung vị $xy \vee yz \vee zx$ ở tầng giữa, cạnh $x$, $y$ và $z$.
:::

Dàn của @prop:dml-free-distributive là *dàn phân phối tự do* trên ba phần tử sinh. Tên gọi này có nghĩa như sau. Cho $a$, $b$, $c$ là ba phần tử bất kỳ của một dàn phân phối $K$. Khi đó ánh xạ thay $x$, $y$, $z$ trong mỗi dạng chuẩn @eq:dml-normal-form bằng $a$, $b$, $c$ là một đồng cấu dàn vào $K$. Nó được định nghĩa tốt, vì 18 dạng chuẩn là các phần tử khác nhau. Nó là một đồng cấu, vì hội và giao của hai dạng chuẩn được tính bằng cùng các quy tắc trên các họ tập trong mỗi dàn phân phối. Một số sách thêm một $\hat{0}$ và một $\hat{1}$ mới và được 20 phần tử, tức là số phản xích gồm các tập con bất kỳ của một tập ba phần tử.

Gói `examples/D13/lattice` tính dàn con này bên trong 20 tập trên của hình lập phương. Vòng lặp lấy từng phần tử của một danh sách đang lớn dần và thêm vào danh sách các hội và các giao của phần tử đó với mọi phần tử đứng trước, nếu chúng chưa có trong danh sách:

```go file=examples/D13/lattice/lattice.go region=generate
for i := 0; i < len(list); i++ {
    for k := 0; k <= i; k++ {
        for _, v := range []int{l.join[list[i]][list[k]], l.meet[list[i]][list[k]]} {
            if !in[v] {
                in[v] = true
                list = append(list, v)
            }
        }
    }
}
```

Khi phần tử $i$ được lấy ra, nó được kết hợp với mỗi phần tử đứng trước $k \le i$. Mỗi phần tử đứng sau được kết hợp với nó khi đến lượt phần tử đứng sau đó. Vậy cuối cùng danh sách đóng đối với cả hai phép toán. Với $X_1$, $X_2$, $X_3$, vòng lặp dừng ở 18 phần tử, và phép thử kiểm tra số này.

## Các luật yếu hơn

Với luật môđula, số phần tử tăng lên. Năm 1900, R. Dedekind mô tả dàn môđula lớn nhất mà ba phần tử sinh ra, và dàn đó có 28 phần tử [@dedekind1900]. Ta không chứng minh rằng không thể có nhiều hơn. Nhưng số 28 có đạt được. Lấy các cặp $(x, p)$, $(y, q)$, $(z, r)$, mỗi cặp gồm một phần tử sinh của dàn 18 phần tử và một phần tử ở giữa của $M_3$. Tích của hai dàn này là dàn môđula, và một phép thử của chương trình kiểm tra rằng ba cặp đó sinh ra 28 cặp. Chứng minh của @thm:dml-diamond gợi ý lý do. Trong một dàn phân phối, các phần tử $d = xy \vee yz \vee zx$ và $u = (x \vee y)(y \vee z)(z \vee x)$ của chứng minh đó bằng nhau. Trong một dàn môđula, khi luật phân phối không đúng với $x$, $y$, $z$, chúng khác nhau, và một hình thoi xuất hiện giữa chúng.

Khi không có luật nào ngoài các luật của @prop:dml-laws, số phần tử không bị chặn: ba phần tử của một dàn có thể sinh ra một dàn con vô hạn. Năm 1941, P. M. Whitman chứng minh rằng dàn tự do trên ba phần tử sinh có một dàn con là dàn tự do trên vô số phần tử sinh [@czedligyenizsekunos2019]. Vậy nó vô hạn. Trong mỗi dàn, hai phần tử sinh cho nhiều nhất bốn phần tử, $x$, $y$, $x \wedge y$ và $x \vee y$ (@exr:dml-two-chains xét hai xích thay cho hai phần tử).

Các dàn của chương này cũng xuất hiện trong đại số. Các quan hệ tương đẳng của một cấu trúc đại số lập thành một dàn, và cuốn A14 về dàn và đại số phổ dụng nghiên cứu các dàn này. Có một câu hỏi cũ: mỗi dàn hữu hạn có phải là dàn tương đẳng của một đại số hữu hạn không? Một bản thảo của OpenAI ngày 24 tháng 9 năm 2026 khẳng định rằng câu trả lời là không [@openai2026flrp]. Tính đến ngày 29 tháng 12 năm 2026, bản thảo này chưa được bình duyệt, và ta không tìm thấy bài báo nào đã được bình duyệt mà giải quyết câu hỏi này. Không có chứng minh nào của cuốn sách này dùng khẳng định đó hoặc phủ định của nó.

## Đi tiếp từ đây

Mỗi dàn hữu hạn là một dàn tập đóng (@prop:dml-representation). Với các dàn phân phối, ta có một bức tranh tốt hơn nhiều. Các tập trên của hình lập phương trong @prop:dml-free-distributive là một ví dụ. Một dàn phân phối hữu hạn $L$ là dàn các tập con đóng theo chiều đi xuống của một tập sắp thứ tự hữu hạn, và tập sắp thứ tự đó là tập $\operatorname{Irr}(L)$ các phần tử bất khả quy đối với hội của nó. Chương 5 của cuốn sách này chứng minh định lý này của Birkhoff, và phát triển tiếp từ đó. Chương 6 tính các hàm Möbius của các dàn, và các Chương 8 và 9 chuyển sang các dàn nửa môđula của các matroid.

::: check chk:dml-free

1. Viết $x \wedge (y \vee (x \wedge z))$ dưới dạng @eq:dml-normal-form.
2. Những phần tử nào trong 18 phần tử nằm dưới $x$?
3. Những phần tử nào trong 18 phần tử là bất khả quy đối với hội trong dàn gồm 18 phần tử đó?
:::
