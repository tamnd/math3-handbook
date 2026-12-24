---
title: "Những đường cong biến mất"
source: content/N20-geometric-measure-theory/08-currents/01-curr-opening.md
source_hash: "b7ed8b78"
translator: agent
reviewed_by: ""
---

Một màng xà phòng trên một sợi dây là một mặt có diện tích nhỏ nhất. Phương pháp trực tiếp lấy các mặt $S_1, S_2, \dots$ có cùng một biên, với diện tích tiến tới giá trị nhỏ nhất, rồi tìm một giới hạn. Mục này cho thấy hai cách mà giới hạn của các tập bị hỏng, và một cách mà giới hạn cho kết quả đúng.

## Các đường tròn nhỏ

Cho $C_{k,1}, \dots, C_{k,k}$ là các đường tròn của @fig:curr-opening, mỗi đường chạy ngược chiều kim đồng hồ. Chúng là biên của các hình tròn $D_{k,i}$ bán kính $1/k$, và các hình tròn này không chồng lên nhau. Với một $1$-dạng trơn $\omega = a \, dx + b \, dy$, định lý Stokes cho
$$ \sum_{i=1}^k \int_{C_{k,i}} \omega = \sum_{i=1}^k \int_{D_{k,i}} \Big( \frac{\partial b}{\partial x} - \frac{\partial a}{\partial y} \Big) dx \, dy . $$
Vế phải không quá $k \cdot \frac{\pi}{k^2} = \frac{\pi}{k}$ lần giá trị lớn nhất của $\big| \frac{\partial b}{\partial x} - \frac{\partial a}{\partial y} \big|$ trên hình vuông. Vậy các đường tròn tác động lên mỗi dạng trơn ngày càng yếu. Theo nghĩa phiếm hàm, chúng hội tụ tới $0$.

Các giới hạn khác không cho cùng kết quả. Nếu các đường tròn được rải đều, thì hợp của chúng hội tụ tới cả hình vuông theo nghĩa tập hợp, và độ dài của chúng hội tụ yếu-sao tới một bội của diện tích. Các phiếm hàm quên đi các đường tròn nhỏ, vì những đường này gần như không bao quanh gì cả.

## Các xúc tu mảnh

Ví dụ thứ hai nằm ngay trong bài toán về diện tích nhỏ nhất. Mặt có diện tích nhỏ nhất trong $\mathbb{R}^3$ với biên là đường tròn đơn vị là hình tròn phẳng $D$. Lấy $k \ge 2$ điểm của $D$ sao cho các hình tròn bán kính $k^{-2}$ quanh chúng rời nhau và nằm trong $D$. Cắt bỏ các hình tròn này, và đặt lên mỗi lỗ một hình trụ mảnh có chiều cao $1$ và có nắp. Gọi mặt có $k$ xúc tu này là $S_k$ (@fig:curr-tentacle).

::: figure fig:curr-tentacle {fig=n20-curr-tentacle width=0.95}
Mặt $S_k$ nhìn từ bên cạnh, với bán kính của các xúc tu được phóng lớn. (a) Một vài xúc tu. (b) Nhiều xúc tu hơn và mảnh hơn. Chúng vươn tới chiều cao $1$ trên một tập điểm ngày càng dày.
:::

Các nắp thay cho các lỗ, nên chỉ các mặt bên làm tăng diện tích:
$$ \operatorname{area}(S_k) = \pi + k \cdot 2\pi k^{-2} \cdot 1 = \pi + \frac{2\pi}{k} . $$
Vậy các mặt $S_k$ có đúng biên cần có, và diện tích của chúng tiến tới giá trị nhỏ nhất. Nếu các điểm trở nên trù mật trong $D$, thì các mặt hội tụ theo nghĩa tập hợp tới hình trụ đặc $D \times [0, 1]$.

Với một $2$-dạng trơn $\omega$ trên $\mathbb{R}^3$, sự sai khác là nhỏ. Phần của $S_k$ không nằm trong $D$, cùng với $k$ hình tròn nhỏ, là biên của các xúc tu đặc. Thể tích của chúng là $k \cdot \pi k^{-4} = \pi/k^3$. Theo định lý Stokes, ta có
$$ \Big| \int_{S_k} \omega - \int_D \omega \Big| \le \frac{\pi}{k^3} \max |d\omega| \to 0 . $$
Theo nghĩa phiếm hàm, các mặt hội tụ tới hình tròn.

## Những gì ta giữ lại

Trong cả hai ví dụ, hiệu của hai mặt là biên của một vật có thể tích nhỏ. Ý tưởng này trở thành chuẩn phẳng của @sec:curr-flat-norm. Đổi lại, ta mất một điều. Trong ví dụ thứ nhất, giới hạn có độ dài nhỏ hơn mỗi phần tử của dãy. Khối lượng của một giới hạn có thể nhỏ hơn, và ta sẽ thấy rằng nó không thể lớn hơn.

Để đo một phiếm hàm trên các dạng, trước hết ta đo các dạng tại một điểm (@sec:curr-comass).

::: check chk:curr-opening
1. Thay bán kính $1/k$ của $k$ đường tròn bằng $1/\sqrt{k}$. Ước lượng bằng các hình tròn cho điều gì? Nó có còn là một ước lượng tiến tới $0$ không?
2. Vì sao nắp của một xúc tu không làm tăng diện tích?
3. Đưa ra một dãy đường cong kín có độ dài tiến tới vô cực mà vẫn hội tụ tới $0$ theo nghĩa phiếm hàm.
:::
