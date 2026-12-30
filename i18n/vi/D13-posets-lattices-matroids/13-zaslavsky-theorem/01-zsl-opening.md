---
title: "Bảy và một"
source: content/D13-posets-lattices-matroids/13-zaslavsky-theorem/01-zsl-opening.md
source_hash: "47c237c6"
translator: agent
reviewed_by: ""
---

Trong @sec:har-opening, giá trị $\chi(\mathcal{A}, -1)$ đếm các phần mà ba đường thẳng cắt ra từ mặt phẳng. Giá trị tại $t = 1$ cũng đếm một thứ. Hãy xem lại bốn vị trí của ba đường thẳng, và lần này hỏi những phần nào bị chặn, tức là những phần nào nằm gọn trong một hình tròn.

Trong trường hợp 1, đa thức là $t^2 - 3t + 3$. Giá trị của nó tại $t = 1$ là $1$, và @fig:zsl-seven cho thấy chính xác một phần bị chặn, đó là tam giác. Trong trường hợp 2, đa thức là $t^2 - 3t + 2 = (t - 1)(t - 2)$. Giá trị của nó tại $t = 1$ là $0$, và không phần nào nằm gọn trong một hình tròn. Trường hợp 3 có cùng đa thức đó, và một lần nữa không phần nào nằm gọn trong một hình tròn: mỗi phần chứa một nửa đường thẳng song song với hai đường thẳng song song.

Trường hợp 4 có vẻ phá vỡ quy luật này. Đa thức là $t^2 - 3t$, giá trị của nó tại $t = 1$ là $-2$, bốn phần là các dải, và không dải nào nằm gọn trong một hình tròn. Nhưng ở đây ba đường thẳng song song, và sắp xếp có hạng $1$. Nếu bỏ qua phương của các đường thẳng, hình vẽ là ba điểm trên một đường thẳng, và ba điểm này cắt đường thẳng thành bốn khoảng. Hai trong số bốn khoảng này có độ dài hữu hạn, và $(-1)^1 \cdot (-2) = 2$.

Vậy trong cả bốn trường hợp, $(-1)^{2} \chi(\mathcal{A}, -1)$ là số phần, và $(-1)^{\operatorname{rank} \mathcal{A}} \chi(\mathcal{A}, 1)$ là số phần bị chặn theo các hướng mà các đường thẳng nhìn thấy. Đây có phải là tình cờ không? Chương này chứng minh rằng không phải, với mọi sắp xếp siêu phẳng trong $\mathbb{R}^n$. Đó là định lý Zaslavsky.

@sec:zsl-regions làm cho khái niệm phần trở nên chính xác dưới tên miền, và định nghĩa các miền bị chặn “theo các hướng mà các siêu phẳng nhìn thấy”. @sec:zsl-theorem chứng minh định lý bằng hệ thức truy hồi của @sec:har-recursion. Sau đó định lý đếm các miền của các sắp xếp trong Chương 12 (@sec:zsl-counting), các thứ tự và các định hướng không chu trình (@sec:zsl-orientations), và các mặt có mọi số chiều (@sec:zsl-faces). @sec:zsl-beta xem các miền bị chặn như một bất biến của một matroid, và @sec:zsl-shi đếm các miền của sắp xếp Shi bằng những chiếc xe đi tìm chỗ đỗ. @sec:zsl-outlook nhìn ra ngoài các số thực.

::: check chk:zsl-opening

1. Hai đường thẳng cắt nhau tại một điểm. Tìm $\chi(\mathcal{A}, t)$, các giá trị của nó tại $t = -1$ và $t = 1$, và các phần.
2. Theo @ex:har-general-lines, bốn đường thẳng ở vị trí tổng quát có $\chi(\mathcal{A}, t) = t^2 - 4t + 6$. Dự đoán số phần và số phần bị chặn, rồi kiểm tra bằng một hình vẽ.
:::
