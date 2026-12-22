---
title: "Chuyển động không có lực"
source: content/G8-riemannian-geometry/03-geodesics-exponential-map/01-rgeo-opening.md
source_hash: "dfb01fae"
translator: agent
reviewed_by: ""
---

Cho $S$ là một mặt trong $\mathbb{R}^3$, và cho một hạt có khối lượng $1$ chuyển động trên $S$ với vị trí $\gamma(t)$. Theo định luật Newton, gia tốc $\gamma''(t)$ là tổng các lực. Nếu không có ma sát, và lực duy nhất là lực giữ hạt trên $S$, thì $\gamma''(t)$ vuông góc với $S$ tại $\gamma(t)$. Điều này nói rằng phần tiếp xúc của $\gamma''$ bằng $0$.

Theo @prop:lcc-submanifold, phần tiếp xúc của $\gamma''$ là $D_t \gamma'$, với liên thông Levi-Civita của mêtric mà $\mathbb{R}^3$ cảm sinh trên $S$. Vậy điều kiện là
$$ D_t \gamma' = 0 . $$ {#eq:rgeo-no-force}
Mặt và không gian bên ngoài nó đã biến mất khỏi phương trình, và chỉ còn lại mêtric.

Bạn có thể đọc ra ngay một hệ quả. Ta có $\frac{d}{dt} |\gamma'|^2 = 2 \langle \gamma'', \gamma' \rangle = 0$, vì $\gamma''$ vuông góc với mặt còn $\gamma'$ tiếp xúc với mặt. Vậy tốc độ không đổi.

Trên mặt cầu đơn vị, đường cong $\gamma(t) = (\cos t, \sin t, 0)$ có $\gamma'' = -\gamma$, và vectơ này vuông góc với mặt cầu. Vậy hạt cườm chuyển động trên một đường tròn lớn. Vĩ tuyến $c(t) = (\cos t, \sin t, 1)/\sqrt{2}$ có $c'' = -(\cos t, \sin t, 0)/\sqrt{2}$. Vectơ $(\cos t, \sin t, -1)$ tiếp xúc với mặt cầu tại $c(t)$, và tích của nó với $c''$ là $-1/\sqrt{2}$. Vậy $c''$ không vuông góc với mặt cầu, và cần có một lực để đi theo đường tròn này.

Đường đi của hạt cườm có phải là đường ngắn nhất giữa các điểm của nó không? Trên mặt cầu, nó là đường ngắn nhất chừng nào nó không dài hơn $\pi$. Sau đó, đi theo chiều kia của cùng đường tròn lớn ấy thì ngắn hơn. Vậy câu trả lời phải là “trong một thời gian ngắn”. Ba câu hỏi dẫn ta đi qua chương này.

1. Những đường đi nào xuất phát từ một điểm $p$, và chúng phụ thuộc vào điều kiện đầu như thế nào?
2. Khi nào một đường đi như vậy là đường cong ngắn nhất giữa hai đầu mút của nó?
3. Làm thế nào để tìm một đường đi từ $p$ đến $q$?

::: check chk:rgeo-opening
1. Một hạt chuyển động trên một mặt trụ tròn mà không có lực dọc theo mặt. Trên một đường đi thẳng đứng lên trên, $\gamma''$ là gì?
2. Đường cong $c(t) = \gamma(2t)$ là đường đi của cùng hạt cườm đó với tốc độ gấp đôi. Đường cong $c$ có thỏa mãn @eq:rgeo-no-force không? Còn $\gamma(t^2)$ thì sao?
3. Vì sao không có lực nào tác dụng dọc theo xích đạo, nhưng lại có một lực dọc theo mỗi vĩ tuyến khác?
:::
