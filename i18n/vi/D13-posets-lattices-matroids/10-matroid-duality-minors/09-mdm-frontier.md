---
title: "Danh sách các minor cấm"
source: content/D13-posets-lattices-matroids/10-matroid-duality-minors/09-mdm-frontier.md
source_hash: "60416e15"
translator: agent
reviewed_by: ""
---

Một lớp matroid chứa mọi minor và mọi bản sao đẳng cấu của các matroid trong lớp đó được mô tả bởi các minor cấm của nó (@def:mdm-excluded-minor). Phần 3 của @prop:mdm-representable-dual chỉ ra rằng các matroid biểu diễn được trên một trường cố định tạo thành một lớp như vậy. Mục này phát biểu các danh sách đã biết cho các trường nhỏ, đếm các matroid nhỏ bằng chương trình của chúng tôi, và phát biểu hai giả thuyết của Rota. Ngoài một nhận xét về các matroid chính quy, mục này không chứng minh điều gì.

## Các danh sách đã biết

Một matroid biểu diễn được trên $\mathbb{F}_3$ được gọi là matroid *tam phân*. Bảng sau nêu các minor cấm của bốn lớp, sai khác một phép đẳng cấu. Ở đây $F_7^*$ là đối ngẫu của matroid Fano $F_7$ của @def:mtd-fano.

| Lớp | Minor cấm | Nguồn |
|---|---|---|
| nhị phân | $U_{2,4}$ | @thm:mdm-binary; Tutte 1958 [@tutte1958] |
| tam phân | $U_{2,5}$, $U_{3,5}$, $F_7$, $F_7^*$ | Bixby [@bixby1979] và Seymour [@seymour1979], 1979 |
| chính quy | $U_{2,4}$, $F_7$, $F_7^*$ | Tutte 1958 [@tutte1958] |
| đồ thị | $U_{2,4}$, $F_7$, $F_7^*$, $M(K_{3,3})^*$, $M(K_5)^*$ | Tutte, theo phát biểu trong [@geelengerardswhittle2014] |

Chương này chứng minh hàng đầu tiên. Với các hàng khác, chương này chỉ chứng minh rằng các matroid được liệt kê nằm ngoài lớp. Theo @prop:mdm-line, $U_{2,5}$ không là tam phân, và theo phần 2 của @prop:mdm-representable-dual, đối ngẫu $U_{3,5}$ của nó cũng không là tam phân. Theo @prop:mdm-fano, $F_7$ không là tam phân, và do đó $F_7^*$ không là tam phân. Vậy không matroid nào trong $U_{2,4}$, $F_7$, $F_7^*$ là chính quy, vì $U_{2,4}$ không là nhị phân. Các matroid đồ thị là chính quy, nên ba matroid này cũng không là matroid đồ thị. Chứng minh của @thm:mdm-planar chỉ ra rằng $M(K_5)^*$ và $M(K_{3,3})^*$ không là matroid đồ thị. Phần khó của mỗi hàng là chứng minh rằng không có minor cấm nào khác, và ta không chứng minh điều đó.

Các hàng còn cho thêm một sự kiện. Một matroid vừa nhị phân vừa tam phân thì không có minor nào đẳng cấu với $U_{2,4}$, vì $U_{2,4}$ không là nhị phân. Nó không có minor nào đẳng cấu với $F_7$ hoặc $F_7^*$, vì các matroid này không là tam phân. Vậy theo hàng thứ ba, nó là chính quy. Ngược lại, một matroid chính quy biểu diễn được trên mọi trường, nên nó vừa nhị phân vừa tam phân. Vậy các matroid chính quy chính là các matroid vừa nhị phân vừa tam phân. @fig:mdm-map vẽ các lớp này thành các miền, với một ví dụ trong mỗi phần.

::: figure fig:mdm-map {fig=d13-mdm-map width=0.9}
Các lớp matroid. Một miền nằm trong một miền khác khi lớp này nằm trong lớp kia. Phần chung được tô màu của các matroid nhị phân và các matroid tam phân là lớp các matroid chính quy. Matroid Vámos $V_8$ không biểu diễn được trên trường nào (@thm:mdm-vamos), và $U_{2,5}$ biểu diễn được trên $\mathbb{F}_4$ theo @prop:mdm-line.
:::

Với trường $\mathbb{F}_4$ có bốn phần tử, Geelen, Gerards và Kapoor đã tìm ra danh sách vào năm 2000 [@geelengerardskapoor2000]. Theo tường thuật trong [@geelengerardswhittle2014], danh sách này có bảy minor cấm. Với $\mathbb{F}_5$ và các trường lớn hơn, cuốn sách này không biết danh sách nào.

## Chương trình kiểm tra những gì

Chương trình của chúng tôi trong `examples/D13/minors/` liệt kê các matroid có nhiều nhất 6 phần tử, sai khác một phép đẳng cấu. Với mỗi matroid, nó tìm các biểu diễn trên $\mathbb{F}_2$, $\mathbb{F}_3$ và $\mathbb{F}_5$, và tìm các minor đẳng cấu với $U_{2,4}$, $U_{2,5}$ và $U_{3,5}$. Trên các matroid này, nó xác nhận hai hàng đầu của bảng. Nó cũng kiểm tra rằng $F_7$ và $F_7^*$ không là tam phân, trong khi mọi matroid nhận được từ chúng bằng một phép xóa hoặc một phép co đều là tam phân. Số các matroid mà chương trình tìm thấy được cho trong bảng sau.

| Số phần tử | 0 | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|---|
| mọi matroid | 1 | 2 | 4 | 8 | 17 | 38 | 98 |
| nhị phân | 1 | 2 | 4 | 8 | 16 | 32 | 68 |
| tam phân | 1 | 2 | 4 | 8 | 17 | 36 | 85 |
| trên $\mathbb{F}_5$ | 1 | 2 | 4 | 8 | 17 | 38 | 98 |

Hàng đầu tiên khớp với các số của @sec:mtd-small. Trên 4 phần tử, matroid duy nhất không là nhị phân là $U_{2,4}$. Mọi matroid có nhiều nhất 6 phần tử đều biểu diễn được trên $\mathbb{F}_5$.

## Hai giả thuyết của Rota

Năm 1970, G.-C. Rota đưa ra giả thuyết rằng với mỗi trường hữu hạn, lớp các matroid biểu diễn được trên trường đó chỉ có hữu hạn minor cấm, sai khác một phép đẳng cấu [@geelengerardswhittle2014]. Các danh sách cho $\mathbb{F}_2$, $\mathbb{F}_3$ và $\mathbb{F}_4$ là các trường hợp đã biết của giả thuyết này. Tháng 8 năm 2014, Geelen, Gerards và Whittle công bố một bản tổng quan về một chứng minh, và viết rằng bản viết đầy đủ sẽ mất vài năm [@geelengerardswhittle2014]. Một bản thảo của Geelen và Hoersch ngày 8 tháng 5 năm 2018 vẫn nói về “chứng minh đã được thông báo của Giả thuyết Rota” [@geelenhoersch2018]. Đến tháng 12 năm 2026, chúng tôi không tìm thấy chứng minh đầy đủ ở dạng đã in, và cuốn sách này không dùng giả thuyết đó ở bất kỳ chỗ nào.

Hầu hết các matroid nằm ngoài tất cả các danh sách này. Nelson đã chứng minh rằng tỉ lệ các matroid biểu diễn được trong số các matroid trên $n$ phần tử dần tới $0$ khi $n \to \infty$ [@nelson2018]. Bản tổng quan năm 2014 vẫn gọi đây là một bài toán mở.

Giả thuyết thứ hai là về các cơ sở. Cho $B_1, \dots, B_n$ là các cơ sở của một không gian vectơ có số chiều $n$, như vậy có tất cả $n^2$ vectơ. Một *cơ sở ngang* là một cơ sở chứa đúng một vectơ của mỗi $B_i$. Năm 1989, Rota đưa ra giả thuyết rằng $n^2$ vectơ đó có thể chia thành $n$ cơ sở ngang rời nhau, và rằng điều tương tự cũng đúng với $n$ cơ sở của một matroid bất kỳ có hạng $n$ [@montgomerysauermann2025]. Nói cách khác, các vectơ lấp đầy một bảng $n \times n$ có hàng thứ $i$ là $B_i$ và có các cột là các cơ sở.

Viết $o(n)$ cho một đại lượng $f(n)$ thỏa mãn $f(n)/n \to 0$ khi $n \to \infty$. Pokrovskiy đã chứng minh rằng luôn có $n - o(n)$ tập độc lập rời nhau có kích thước $n - o(n)$, mỗi tập chứa nhiều nhất một phần tử của mỗi $B_i$ [@pokrovskiy2025]. Một bản thảo của Montgomery và Sauermann ngày 7 tháng 8 năm 2025 thông báo sự tồn tại của $(1 - o(1))\, n$ cơ sở ngang rời nhau [@montgomerysauermann2025]. Hai bản thảo của Ercan ngày 7 tháng 12 năm 2026 thông báo nhiều hơn. Bản thứ nhất thông báo một chứng minh của giả thuyết với số chiều $p$ trên mọi trường mà trong đó $p \cdot 1 = 0$, với mỗi số nguyên tố $p$ [@ercan2026a]. Bản thứ hai thông báo rằng giả thuyết đúng cho các matroid chính quy có hạng bất kỳ không quá 121, dựa trên các số đếm đã biết của hình vuông Latin [@ercan2026b]. Một hình vuông Latin cấp $n$ là một bảng $n \times n$ trong đó mỗi hàng và mỗi cột chứa mỗi số $1, \dots, n$ đúng một lần. Cuốn sách này không dùng bản thảo nào trong số đó.

## Tiếp theo là gì

Phép xóa và phép co cũng là động lực của các phép đếm. Với một đồ thị, số cây khung và số cách tô màu đều tuân theo một quy tắc so sánh $G$ với $G \setminus e$ và $G / e$. Chương tiếp theo gom mọi phép đếm như vậy vào một đa thức của một matroid, với một quy tắc chung cho cả hai phép toán.

::: check chk:mdm-frontier

1. Chỉ ra rằng $U_{2,5}$ là một minor cấm đối với các matroid tam phân. Dùng @prop:mdm-line và @prop:mdm-minors.
2. $M(K_4)$ có là tam phân không? Matroid $F_7^-$ của @def:mtd-fano có là chính quy không?
3. Trong $\mathbb{Q}^2$, cho $B_1 = \{e_1, e_2\}$ và $B_2 = \{e_1 + e_2, e_1\}$. Viết bảng $2 \times 2$ của giả thuyết cơ sở của Rota.
:::
