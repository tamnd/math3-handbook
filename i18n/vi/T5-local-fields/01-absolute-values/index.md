---
title: "Giá trị tuyệt đối và định lý Ostrowski"
source: content/T5-local-fields/01-absolute-values/index.md
source_hash: "7d769b44"
translator: agent
reviewed_by: ""
---

Xét hàm hữu tỉ $f = \frac{t^2 - 1}{t^3}$. Nó có không điểm đơn tại $1$ và tại $-1$, và có cực điểm cấp $3$ tại $0$. Như vậy thừa một cực điểm. Điều gì xảy ra khi $t$ lớn? Khi đó $f$ gần với $\frac 1t$, nên nó có một không điểm đơn tại vô cực. Bây giờ tổng đã đúng: $1 + 1 + 1 - 3 = 0$. @fig:labs-opening cho thấy bốn cấp này.

::: figure fig:labs-opening {fig=t5-labs-opening width=0.95}
Các cấp của $\frac{t^2 - 1}{t^3}$ tại các điểm của đường thẳng, với điểm ở vô cực nằm bên phải. Ba không điểm cấp $1$ đứng phía trên đường thẳng, và cực điểm cấp $3$ treo phía dưới. Tại mọi điểm khác, cấp là $0$.
:::

Số $\frac23$ cũng có một danh sách như vậy. Nó chia hết cho $2$ một lần, và cho $3$ âm một lần. Ở đây sự cân bằng là giữa các độ lớn: $\lvert \frac23 \rvert_2 = \frac12$, $\lvert \frac23 \rvert_3 = 3$, độ lớn thông thường là $\frac23$, và tích của ba số này là $1$.

Mỗi số trong một danh sách như vậy ứng với một chỗ. T2 đã định nghĩa các chỗ của $\mathbb{Q}$ và của một trường số. Chương này định nghĩa chúng cho mọi trường, tìm các chỗ của $k(t)$ tầm thường trên $k$, và chứng tỏ rằng hữu hạn chỗ thì độc lập với nhau. Phần cuối chương chứng tỏ rằng chỉ có $\mathbb{R}$ và $\mathbb{C}$ là đầy đủ với một giá trị tuyệt đối Archimedes. Mọi trường đầy đủ khác trong cuốn này đều thỏa mãn bất đẳng thức tam giác mạnh.

## Mục tiêu

Sau chương này bạn có thể:

- xác định trong một dòng một giá trị tuyệt đối có phải là phi Archimedes hay không, và vẽ các đĩa của nó thành các nút của một cây;
- chuyển đổi giữa một giá trị tuyệt đối, một định giá và một vành định giá, và nói khi nào hai trong số chúng cho cùng một chỗ;
- tìm một số hữu tỉ gần các số cho trước tại nhiều số nguyên tố và trên đường thẳng thực, và chứng minh rằng luôn có một số như vậy;
- liệt kê các chỗ của $k(t)$ tầm thường trên $k$, và kiểm tra công thức tích cho một hàm hữu tỉ;
- tính chuẩn Gauss của một đa thức với mỗi bán kính, và dùng nó để chứng minh bổ đề Gauss trong một dòng;
- chứng minh rằng một trường đầy đủ với một giá trị tuyệt đối Archimedes là $\mathbb{R}$ hoặc $\mathbb{C}$.

## Kiến thức cần có

Từ T2, Chương 11, bạn cần [[absolute-value-on-field|các giá trị tuyệt đối trên một trường]] với phép thử trên các số nguyên (@prop:padl-nonarchimedean), [[ostrowski-theorem|định lý Ostrowski]] cho $\mathbb{Q}$ (@thm:padl-ostrowski), [[product-formula|công thức tích]] (@prop:padl-product) và bổ sung đầy đủ của một trường (@lem:padl-completion). Từ A7, Chương 10, bạn cần [[valuation-ring|các vành định giá]] và [[discrete-valuation-ring|các vành định giá rời rạc]]. Từ A4, bạn cần tính phân tích duy nhất trong $k[t]$. Chứng minh trong @sec:labs-archimedean còn dùng hai kết quả: một hàm thực liên tục trên một [[compact-set|tập compact]] có một giá trị nhỏ nhất, và một mở rộng đại số của $\mathbb{R}$ nhúng được vào $\mathbb{C}$ (A5, @thm:aclo-uniqueness).

Trong chương này, $K$ là một trường và $\lvert x \rvert$ là một giá trị tuyệt đối trên $K$. Giá trị tuyệt đối thông thường trên $\mathbb{Q}$, $\mathbb{R}$ và $\mathbb{C}$ được viết là $\lvert x \rvert_\infty$ khi có một giá trị tuyệt đối khác đứng bên cạnh, và $\lvert x \rvert_p$ là [[p-adic-absolute-value|giá trị tuyệt đối $p$-adic]] với $\lvert p \rvert_p = \frac 1p$. Chữ $k$ chỉ trường hằng số trong $k(t)$, hoặc trường thặng dư của $K$.
