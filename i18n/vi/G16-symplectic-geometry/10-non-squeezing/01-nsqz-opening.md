---
title: "Lỗ kim"
source: content/G16-symplectic-geometry/10-non-squeezing/01-nsqz-opening.md
source_hash: "00000000"
translator: agent
reviewed_by: ""
---

Hình cầu mở $B^4(1)$ có thể tích $\frac12\pi^2 = 4.93$. Hình trụ mở $Z(\frac1{10}) = \{ |z_1| < \frac1{10} \}$ trong $\mathbb{R}^4$ thì mảnh, nhưng nó có thể tích vô hạn, vì các tọa độ $q_2$ và $p_2$ là tự do. Vậy thể tích không cho lý do nào chống lại một ánh xạ đặt hình cầu vào trong hình trụ này.

## Một ánh xạ giữ nguyên thể tích

Ánh xạ tuyến tính
$$ (q_1, p_1, q_2, p_2) \mapsto \bigl(\tfrac1{10}q_1,\ \tfrac1{10}p_1,\ 10\,q_2,\ 10\,p_2\bigr) $$ {#eq:nsqz-needle}
có định thức $1$, nên nó giữ nguyên thể tích. Ảnh của hình cầu nằm trong $Z(\frac1{10})$. Nó dài $20$ đơn vị theo các hướng $q_2$ và $p_2$. Phần (b) của @fig:nsqz-needle cho thấy một ánh xạ như vậy, với $\frac25$ thay cho $\frac1{10}$. Hình cầu chui qua lỗ kim sau khi bị kéo rất dài.

Hãy xem một điểm của $\mathbb{R}^4$ là trạng thái của hai hạt trên một đường thẳng, với các vị trí $q_1$, $q_2$ và các động lượng $p_1$, $p_2$. Một phép đo cho ta một đám các trạng thái có thể có chứ không phải một trạng thái. Ánh xạ @eq:nsqz-needle sẽ làm cho hiểu biết của ta chính xác hơn: sau ánh xạ, cả vị trí lẫn động lượng của hạt thứ nhất đều được biết với sai số trong khoảng $\frac1{10}$. Ta trả giá bằng hạt thứ hai.

## Một ánh xạ đến từ cơ học

Một hệ cơ học di chuyển đám này bằng dòng của một [[hamiltonian-vector-field|trường Hamilton]]. Dòng giữ nguyên dạng $\omega_0 = dq_1 \wedge dp_1 + dq_2 \wedge dp_2$, và do đó nó giữ nguyên thể tích. Ta có thể dựng một hệ, với bất kỳ lực nào ta muốn, có chuyển động làm được điều mà @eq:nsqz-needle làm hay không? Ta hãy thử ba hệ.

1. Hàm $H = -cq_1p_1$ có dòng $q_1 \mapsto e^{-ct}q_1$, $p_1 \mapsto e^{ct}p_1$. Vị trí của hạt thứ nhất trở nên chính xác, và động lượng của nó trải rộng ra đúng bấy nhiêu lần. Hình chiếu của đám này lên mặt phẳng $(q_1, p_1)$ giữ nguyên diện tích $\pi$.
2. Hàm $H = q_1p_2 - q_2p_1$ quay mặt phẳng $(q_1, q_2)$ và mặt phẳng $(p_1, p_2)$ cùng một góc. Sau một phần tư vòng quay, hai hạt đã đổi vai trò cho nhau. Hình chiếu lại là đĩa đơn vị.
3. Hàm $H = -q_1q_2$ cho $p_1 \mapsto p_1 + tq_2$ và $p_2 \mapsto p_2 + tq_1$. Bây giờ hình chiếu là một hình elip có diện tích $\pi\sqrt{1 + t^2}$, lớn hơn $\pi$.

Các dòng này là tuyến tính, và @thm:slin-nonsqueezing cấm mọi ánh xạ symplectic tuyến tính thành công. Chứng minh ở đó so sánh hai hàng của một ma trận. Một dòng với các lực tổng quát có thể uốn và gấp đám này, và tại mỗi điểm đạo hàm của nó là một ma trận khác. Nó có thể biến hình chiếu thành một con rắn dài, mảnh ở mọi chỗ. Nó có thể cuộn hình chiếu vào trong một đĩa nhỏ, và cất phần còn lại của đám này trong các tọa độ khác hay không?

Năm 1985 Gromov chứng minh rằng nó không thể [@gromov1985]. Nếu lúc đầu đám này là một hình cầu bán kính $r$, thì không lúc nào hình chiếu của nó lên mặt phẳng $(q_1, p_1)$ đặt vừa vào một đĩa có bán kính nhỏ hơn $r$. Không cách chọn lực nào giúp được. Đây là định lý mà ta chứng minh trong chương này.

## Một chứng minh phải làm được gì

Phát biểu so sánh hai bán kính, và một ánh xạ có thể có hình dạng bất kỳ. Vậy một chứng minh cần một số thuộc về một tập trong $\mathbb{R}^{2n}$, một số mà không ánh xạ symplectic nào thay đổi, và hữu hạn với hình trụ. Thể tích không đáp ứng được điểm cuối cùng.

Các quỹ đạo đóng cho các số như vậy. Một ánh xạ symplectic đưa các quỹ đạo của một hàm $H$ đến các quỹ đạo của hàm đã được dời $H \circ \varphi^{-1}$, và các chu kỳ không đổi. Trong một hình trụ mảnh, một hàm tăng đến một giá trị lớn nhất lớn phải có một quỹ đạo nhanh. Lý do nhìn thấy được khi $n = 1$. Trong một đĩa có diện tích $a$, một hàm của $\pi|z|^2$ tăng từ $0$ đến giá trị lớn nhất $m$ trên một quãng dài $a$, nên ở đâu đó độ dốc của nó có độ lớn ít nhất là $m/a$. Ta sẽ thấy trong @sec:nsqz-periodic-orbits rằng độ dốc là tần số của quỹ đạo. Nếu $m > a$, thì có một quỹ đạo khép kín sau một thời gian nhỏ hơn $1$.

Trong nhiều hơn hai chiều, hàm có nhiều chỗ hơn để tăng chậm. Điều bất ngờ là chỗ trống này không giúp được gì. Chứng minh tìm quỹ đạo nhanh như một điểm tới hạn của một phiếm hàm trên một không gian các vòng, và một [[linking-argument|lập luận móc nối]] (linking argument) cho thấy điểm này tồn tại.

::: check chk:nsqz-opening
1. Cho một ánh xạ tuyến tính của $\mathbb{R}^4$ có định thức $1$ đặt $B^4(3)$ vào trong $Z(1)$, và tìm độ dài nhỏ nhất của một khoảng chứa các giá trị của $q_2$ trên ảnh.
2. @eq:nsqz-needle cần kéo giãn những số nào trong các số $q_1$, $p_1$, $q_2$, $p_2$? Tìm số $\omega_0(v, w)$ trước và sau ánh xạ, với $v$ và $w$ là các vectơ đơn vị của $q_1$ và $p_1$.
3. Tìm một dòng của một hệ Hamilton trên $\mathbb{R}^4$ đặt hình cầu đơn vị vào trong $\{ |q_1| < \frac1{10} \}$.
:::
