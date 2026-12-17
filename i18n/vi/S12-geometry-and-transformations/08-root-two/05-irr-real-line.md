---
title: Trục số thực
source: content/S12-geometry-and-transformations/08-root-two/05-irr-real-line.md
source_hash: "69d955b4"
translator: agent
reviewed_by: ""
---

Ta biết rằng $\sqrt{2}$ không phải là một phân số. Nhưng nó là một độ dài, đường chéo của một hình vuông cạnh 1. Vậy nó có một vị trí trên trục số, và ta có thể tìm vị trí này bằng compa.

::: algorithm alg:irr-compass (Đặt căn của 2 lên trục số)
1. Vẽ trục số, và trên đoạn từ 0 đến 1 vẽ một hình vuông có cạnh 1.
2. Đặt mũi nhọn của compa tại 0, và mở compa đến góc đối diện của hình vuông. Độ mở là đường chéo, $\sqrt{2}$.
3. Quay compa xuống trục số. Nó gặp trục số tại điểm $\sqrt{2}$.
:::

@fig:irr-compass (a) vẽ các bước. Đây là một phép [[ruler-compass-construction|dựng hình bằng thước và compa]], như trong Chương 3. Phần (b) đặt $\pi$ lên trục số theo một cách khác, với một bánh xe có đường kính 1 lăn đúng một vòng.

::: figure fig:irr-compass {fig=s12-irr-compass width=0.95}
(a) Đường chéo của hình vuông đơn vị dựng trên đoạn từ 0 đến 1 quay xuống trục số và đánh dấu $\sqrt{2}$. (b) Một bánh xe có đường kính 1 lăn đúng một vòng từ 0, và điểm xuất phát trên vành của nó chạm xuống tại $\pi$.
:::

## Phân số ở khắp nơi, nhưng không lấp kín

Giữa hai phân số khác nhau luôn có một phân số thứ ba: trung bình cộng của chúng nằm giữa chúng. Giữa $\frac{7}{5}$ và $\frac{3}{2}$ có $\frac{29}{20}$, giữa $\frac{7}{5}$ và $\frac{29}{20}$ có $\frac{57}{40}$, và cứ thế tiếp tục. Vậy các phân số nằm sát nhau trên mọi phần của trục số. @fig:irr-closer vẽ các phân số của @sec:irr-search gần $\sqrt{2}$. Chúng đến từ bên trái và từ bên phải, ngày càng gần hơn, nhưng không phân số nào rơi đúng vào $\sqrt{2}$.

::: figure fig:irr-closer {fig=s12-irr-closer width=0.9}
Trục trên đi từ 1.3 đến 1.55. Phân số $\frac{7}{5}$ nằm bên trái $\sqrt{2}$, còn $\frac{10}{7}$ và $\frac{3}{2}$ nằm bên phải. Trục dưới phóng to phần từ 1.413 đến 1.417. Phân số $\frac{41}{29}$ nằm bên trái, còn $\frac{99}{70}$ và $\frac{17}{12}$ nằm bên phải. Không có phân số nào nằm đúng tại $\sqrt{2}$.
:::

Vậy các phân số để lại những lỗ hổng trên trục số, dù trong mỗi khoảng nhỏ đều có một phân số. Điểm $\sqrt{2}$ nằm trong một lỗ hổng như vậy, và $\sqrt{3}$, $1 + \sqrt{2}$ và $\pi$ cũng vậy. Có nhiều lỗ hổng hơn phân số rất nhiều, nhưng chứng minh điều này thuộc về một cuốn sách sau.

## Số thập phân không bao giờ dừng và không bao giờ lặp lại

Dạng thập phân của một phân số hoặc dừng lại hoặc lặp lại, như $0.25$ và $0.333\ldots$ Ngoài ra mỗi số thập phân dừng lại hoặc lặp lại là một phân số. Vậy một số vô tỉ có dạng thập phân không bao giờ dừng và không bao giờ lặp lại, như $\sqrt{2} = 1.41421356\ldots$ hoặc $0.101001000100001\ldots$ Số thứ hai có các khối chữ số 0 dài thêm một chữ số mỗi lần.

Mỗi điểm của trục số có một dạng thập phân: cách kẹp trong @sec:sqr-between tìm các chữ số của nó lần lượt từng chữ số một. Và mỗi số thập phân, với các chữ số dừng lại, lặp lại hoặc không dừng cũng không lặp, gọi tên một điểm của trục số. Điều này cho ta họ đầy đủ của các số.

::: definition def:irr-real (Số thực)
Một **số thực** là một số có dạng thập phân dừng lại, lặp lại, hoặc kéo dài mãi mãi mà không lặp lại. Các số thực chính là các điểm của trục số. Một số thực là số hữu tỉ hoặc số vô tỉ, và không thể là cả hai.
:::

@fig:irr-families vẽ các họ số. Các số tự nhiên nằm trong các số nguyên, các số nguyên nằm trong các số hữu tỉ, và các số hữu tỉ cùng với các số vô tỉ tạo thành các số thực.

::: figure fig:irr-families {fig=s12-irr-families width=0.8}
Các số thực gồm hai phần. Các số hữu tỉ chứa các số nguyên, và các số nguyên chứa các số tự nhiên. Các số vô tỉ, như $\sqrt{2}$ và $\pi$, nằm ngoài các số hữu tỉ.
:::

::: example ex:irr-sort (Phân loại các số)
Các số $0.25 = \frac{1}{4}$, $\sqrt{9} = 3$, $\frac{1}{3} = 0.333\ldots$ và $-5$ là số hữu tỉ. Các số $\sqrt{2}$, $\sqrt{40}$, $1 + \sqrt{2}$ và $\pi$ là số vô tỉ. Cả tám số đều là số thực.
:::

::: check chk:irr-real-line
1. Hãy mô tả cách đặt $\sqrt{2}$ lên trục số bằng compa. $-\sqrt{2}$ nằm ở đâu?
2. Tìm một phân số nằm giữa $\frac{41}{29}$ và $\frac{3}{2}$.
3. Chia thành số hữu tỉ và số vô tỉ: $0.75$, $\sqrt{16}$, $\sqrt{17}$, $0.\overline{12}$, $2\pi$.
:::
