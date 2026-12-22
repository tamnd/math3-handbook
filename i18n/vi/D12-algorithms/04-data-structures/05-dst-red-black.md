---
title: "Cây đỏ đen và cây B"
source: content/D12-algorithms/04-data-structures/05-dst-red-black.md
source_hash: "b45526f5"
translator: agent
reviewed_by: ""
---

Một cây AVL lưu một chiều cao tại mỗi nút. Một cây đỏ đen lưu một bit, một màu, và cho phép một sự cân bằng lỏng hơn. Nó là cây cân bằng của nhiều thư viện chương trình. Các quy tắc của nó có nghĩa rõ khi nó được đọc như một cây có các nút chứa tới ba khóa, và cách nhìn này dẫn tới các cây B của cơ sở dữ liệu.

## Màu

Trong mục này, các con không có của một cây tìm kiếm nhị phân được tính là lá, gọi là các lá nil, và chúng không chứa khóa nào. Các nút khác là các nút trong, và $n$ đếm chúng.

::: definition def:dst-red-black (Cây đỏ đen)
Một **cây đỏ đen** là một cây tìm kiếm nhị phân trong đó mỗi nút trong có màu đỏ hoặc đen, và các lá nil có màu đen, sao cho:

1. gốc có màu đen;
2. một nút đỏ không có con đỏ;
3. với mỗi nút $x$, mọi đường đi từ $x$ xuống một lá nil gặp cùng một số nút đen.

Số này, không tính $x$ và có tính lá nil, là [chiều cao đen]{.idx} $\mathrm{bh}(x)$.
:::

::: lean def:dst-red-black
:::

@fig:dst-red-black cho thấy một cây đỏ đen có 10 nút trong. Mỗi đường đi từ gốc xuống một lá nil gặp 3 nút đen, tính cả gốc và lá nil, nên $\mathrm{bh}(\text{gốc}) = 2$. Quy tắc 2 cho phép các nút đỏ kéo dài một số đường đi, nhưng theo quy tắc 3, một đường đi dài nhất dài nhiều nhất gấp đôi một đường đi ngắn nhất.

::: theorem thm:dst-red-black-height (Chiều cao của một cây đỏ đen)
Một cây đỏ đen có $n$ nút trong có chiều cao nhiều nhất $2 \log_2(n + 1)$.
:::

::: proof
Cây con dưới mỗi nút $x$ có ít nhất $2^{\mathrm{bh}(x)} - 1$ nút trong, bằng quy nạp theo chiều cao của $x$ (@exr:dst-red-black-height). Gọi chiều cao là $H$, và lấy một đường đi từ gốc xuống qua $H$ cạnh tới một nút trong rồi tiếp tới một trong các lá nil của nó. Dưới gốc, nó có $H + 1$ nút, nút cuối cùng có màu đen. Theo quy tắc 2, không có hai nút đỏ nào đứng cạnh nhau, nên ít nhất một nửa trong $H + 1$ nút này có màu đen. Vậy $\mathrm{bh}(\text{gốc}) \ge H/2$, và $n \ge 2^{H/2} - 1$. Khi đó $H \le 2 \log_2(n + 1)$.
:::

::: lean thm:dst-red-black-height
:::

Một lần chèn thêm một nút đỏ, điều này giữ quy tắc 3. Nếu nút cha của nó có màu đỏ, quy tắc 2 không thỏa. Việc sửa tô lại màu các nút trên đường đi lên tới gốc và làm nhiều nhất hai phép quay. Một lần xóa làm nhiều nhất ba phép quay [@cormen2022, Chapter 13]. Cả hai tốn $O(\log n)$ bước theo @thm:dst-red-black-height. Vậy một cây đỏ đen thay đổi ít liên kết hơn cho mỗi lần cập nhật so với một cây AVL, cây có thể quay ở mỗi mức trong một lần xóa. Cận chiều cao $2 \log_2(n + 1)$ của nó yếu hơn cận $1.45 \log_2(n + 2)$ của @thm:dst-avl-height, nên các phép tìm kiếm của nó có thể dài hơn một chút.

## Cây đỏ đen như cây 2-3-4

Nút cha của một nút đỏ có màu đen, theo các quy tắc 1 và 2. Gộp mỗi nút đỏ vào nút cha đen của nó. Mỗi nút đen cùng không, một hoặc hai con đỏ của nó trở thành một nút có 1, 2 hoặc 3 khóa và 2, 3 hoặc 4 con. Mọi lá nil ở cùng độ sâu $\mathrm{bh}(\text{gốc})$, vì theo quy tắc 3, mỗi đường đi từ gốc gặp cùng một số nút đen. Một cây tìm kiếm loại này là một [cây 2-3-4]{.idx}. @fig:dst-red-black cho thấy cây 2-3-4 của ví dụ. Theo cách nhìn này, các quy tắc đỏ đen chỉ nói rằng mọi lá của cây 2-3-4 ở cùng một độ sâu. Một bước tô lại màu của phép chèn tương ứng với một lần tách một nút có 4 khóa.

::: figure fig:dst-red-black {fig=d12-dst-red-black width=0.95}
Bên trái, một cây đỏ đen. Các nút đen có màu sẫm, các nút đỏ có màu nhạt, và các lá nil không được vẽ. Bên phải, cây 2-3-4 mà nó mã hóa: mỗi nút đen được gộp với các con đỏ của nó. Gốc chứa 10 và 20, và ba lá chứa 3 và 6, 13 và 16, và 24, 27 và 30.
:::

## Cây B

Dữ liệu trên đĩa được đọc theo các khối vài nghìn byte, và một lần đọc một khối tốn ngang với nhiều bước của bộ xử lý. Vậy một cây tìm kiếm trên đĩa nên có ít mức, và mỗi nút nên lấp đầy một khối. Bayer và McCreight đã tổng quát hóa cây 2-3-4 cho mục đích này [@bayer1972]. Cố định một số $t \ge 2$, gọi là bậc tối thiểu. Một **cây B** là một cây tìm kiếm trong đó:

- mỗi nút chứa từ $t - 1$ tới $2t - 1$ khóa theo thứ tự tăng dần, và gốc chứa từ 1 tới $2t - 1$ khóa;
- một nút trong có $j$ khóa có $j + 1$ con, và các khóa của con thứ $i$ nằm giữa khóa thứ $(i-1)$ và khóa thứ $i$ của nút;
- mọi lá ở cùng một độ sâu.

Một cây 2-3-4 là một cây B với $t = 2$. Giả sử một cây B có chiều cao $h$ chứa $n$ khóa. Gốc có ít nhất 2 con, và mỗi nút trong khác có ít nhất $t$ con. Vậy độ sâu $d \ge 1$ có ít nhất $2t^{d-1}$ nút, mỗi nút có ít nhất $t - 1$ khóa, và
$$
n \ge 1 + (t - 1) \sum_{d=1}^{h} 2t^{d-1} = 2t^h - 1 , \quad \text{nên} \quad h \le \log_t \frac{n + 1}{2} .
$$
Với $t = 500$ và $n = 10^9$ khóa, điều này cho $h \le 3$, nên một phép tìm kiếm đọc nhiều nhất 4 khối. Một lần chèn gặp một nút đầy có $2t - 1$ khóa thì tách nó thành hai nút có $t - 1$ khóa và đưa khóa ở giữa lên nút cha. Một lần tách ở gốc làm cây cao thêm một mức, và đây là cách duy nhất mà chiều cao của nó tăng. Vậy mọi lá vẫn ở cùng một độ sâu [@cormen2022, Chapter 18].

::: check chk:dst-red-black
1. Có thể tô màu một đường đi gồm ba nút trong thành một cây đỏ đen không?
2. Một cây đỏ đen có chiều cao đen 3 tại gốc. Số nút trong nhỏ nhất mà nó có thể có là bao nhiêu?
3. Một cây B với $t = 3$ có chiều cao 2. Số khóa nhỏ nhất và lớn nhất mà nó có thể chứa là bao nhiêu?
:::
