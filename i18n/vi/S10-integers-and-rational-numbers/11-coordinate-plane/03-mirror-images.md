---
title: "Ảnh đối xứng"
source: content/S10-integers-and-rational-numbers/11-coordinate-plane/03-mirror-images.md
source_hash: "0f633572"
translator: agent
reviewed_by: ""
---

Gấp một tờ giấy kẻ ô vuông theo trục $x$, với một giọt mực ướt ở điểm $(3, 2)$. Mực in ra một điểm thứ hai ở nửa kia của tờ giấy. Điểm đó cách 3 đơn vị về bên phải và 2 đơn vị xuống dưới: nó là $(3, -2)$. Nếp gấp giữ nguyên bước đi ngang và biến bước đi lên thành một bước đi xuống bằng như vậy. Ở Chương 2, số đối của một số là ảnh đối xứng của nó qua 0 trên trục số. Trong mặt phẳng, số đối của các tọa độ cho ta ảnh đối xứng qua các trục.

::: proposition prop:quad-mirror (Ảnh đối xứng của một điểm)
Cho $A(a, b)$ là một điểm của mặt phẳng tọa độ.

1. Ảnh đối xứng của $A$ qua trục $x$ là $(a, -b)$.
2. Ảnh đối xứng của $A$ qua trục $y$ là $(-a, b)$.
3. Ảnh đối xứng của $A$ qua gốc tọa độ là $(-a, -b)$. Đó là ảnh của $A$ qua một trục, rồi lấy ảnh qua trục kia.
:::

::: proof
Ảnh đối xứng của $A$ qua trục $x$ nằm trên cùng một đường thẳng đứng với $A$, cách trục $x$ cùng một khoảng, nhưng ở phía bên kia. Cùng một đường thẳng đứng nghĩa là cùng tọa độ thứ nhất $a$. Tọa độ thứ hai $b$ là vị trí của $A$ trên một trục số thẳng đứng. Điểm cách 0 cùng một khoảng ở phía bên kia là số đối $-b$. Vậy ảnh là $(a, -b)$. Với trục $y$, ảnh nằm trên cùng một đường nằm ngang, nên tọa độ thứ hai vẫn là $b$. Tọa độ thứ nhất đổi thành số đối $-a$ của nó, nên ảnh là $(-a, b)$. Với gốc tọa độ, lấy ảnh qua trục $x$, là $(a, -b)$, rồi lấy ảnh của nó qua trục $y$. Việc đó đổi tọa độ thứ nhất thành $-a$ và giữ nguyên $-b$, nên kết quả là $(-a, -b)$.
:::

@fig:quad-mirror cho thấy ba ảnh của $A(3, 2)$. Bốn điểm tạo thành bốn đỉnh của một hình chữ nhật có tâm ở gốc tọa độ.

::: figure fig:quad-mirror {fig=s10-quad-mirror width=0.62}
Điểm $A(3, 2)$ và các ảnh đối xứng của nó: $(3, -2)$ qua trục $x$, $(-3, 2)$ qua trục $y$, và $(-3, -2)$ qua gốc tọa độ. Các đường nét đứt chỉ các nếp gấp.
:::

::: example ex:quad-mirror (Các ảnh đối xứng)
1. Ảnh của $(4, 1)$ qua trục $x$ là $(4, -1)$.
2. Ảnh của $(-5, 3)$ qua trục $y$ là $(5, 3)$, vì số đối của $-5$ là 5.
3. Ảnh của $(-2, -6)$ qua gốc tọa độ là $(2, 6)$.
4. Ảnh của $(0, 4)$ qua trục $y$ lại là $(0, 4)$. Một điểm nằm trên trục đối xứng là ảnh của chính nó, vì $-0 = 0$.
:::

Lấy ảnh cũng đưa một điểm từ góc phần tư này sang góc phần tư khác. Ảnh qua trục $x$ đổi dấu tọa độ thứ hai, nên nó đưa một điểm của góc phần tư I sang góc phần tư IV và một điểm của góc phần tư II sang góc phần tư III. Ảnh qua gốc tọa độ đổi cả hai dấu, nên nó đưa góc phần tư I sang góc phần tư III và góc phần tư II sang góc phần tư IV.

::: example ex:quad-mirror-non (Một ví dụ sai)
Sara nói rằng ảnh của $(3, 2)$ qua gốc tọa độ là $(2, 3)$. Bạn ấy đổi chỗ hai tọa độ. Nhưng $(2, 3)$ vẫn nằm trong góc phần tư I, ở cùng phía với $(3, 2)$ đối với cả hai trục. Một ảnh đối xứng qua gốc tọa độ nằm ở phía bên kia của cả hai trục, nên cả hai dấu phải đổi. Ảnh là $(-3, -2)$.
:::

## Cách làm: tìm ảnh đối xứng

::: example ex:quad-method-mirror (Tìm một ảnh từng bước)
Tìm ảnh của $P(-4, 1.5)$ qua trục $x$, và kiểm tra trên hình vẽ.

Bước 1. Gọi tên trục đối xứng: trục $x$. Tọa độ thứ nhất giữ nguyên.

Bước 2. Đổi tọa độ thứ hai thành số đối của nó: số đối của 1.5 là $-1.5$.

Bước 3. Viết ảnh và đặt cho nó một tên mới: $Q(-4, -1.5)$.

Bước 4. Kiểm tra: $P$ nằm cách 1.5 đơn vị phía trên trục $x$ và $Q$ nằm cách 1.5 đơn vị phía dưới trục đó, cả hai trên đường thẳng đứng qua $-4$. Ảnh của $Q$ qua trục $x$ lại là $P$.
:::

Ảnh đối xứng của một ảnh đối xứng qua cùng một đường thẳng là điểm ban đầu, vì số đối của số đối của một số là chính số đó: $-(-b) = b$.

::: pitfall pit:quad-which-sign (Tọa độ nào thay đổi)
Ảnh qua trục $x$ đổi tọa độ thứ hai, không phải tọa độ thứ nhất. Điều này có vẻ ngược, vì tên của trục là $x$. Nhưng trục đối xứng là trục $x$, và điểm di chuyển lên hoặc xuống qua trục đó. Bước đi lên hoặc xuống là tọa độ thứ hai. Nếu còn phân vân, hãy vẽ phác nhanh một hình.
:::

::: check chk:quad-mirror-images
1. Cho biết ảnh của $(2, -7)$ qua trục $x$, qua trục $y$ và qua gốc tọa độ.
2. Ảnh của một điểm qua trục $y$ là $(6, -1)$. Điểm đó là điểm nào?
3. Một điểm nằm trong góc phần tư II. Ảnh của nó qua gốc tọa độ nằm trong góc phần tư nào?
4. Những điểm nào là ảnh của chính nó qua trục $x$?
:::
