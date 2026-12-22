---
title: "Các đường trắc địa của G3"
source: content/C8-classical-mechanics/03-variational-principles/08-varp-link-g3.md
source_hash: "1ace6f61"
translator: agent
reviewed_by: ""
---

G3 đã gặp các đường trắc địa mà không cần cơ học, như các đường cong trên một mặt không có gia tốc dọc theo mặt. Mục này cho thấy chúng là các chuyển động tự do của @sec:varp-geodesics.

## Đường trắc địa trên mặt {#sec:varp-link-g3-geodesics link=G3}

Với G3 một [[surface-geodesic|đường trắc địa]] trên một mặt $S \subseteq \mathbb{R}^3$ là một đường cong có vận tốc là một trường song song (@def:geo-geodesic). Điều này có nghĩa là gia tốc của nó vuông góc với $S$. Một chuyển động tự do trên $S$ có cùng tính chất: chỉ lực của mặt tác dụng lên nó. Trong một bản đồ, cả hai thỏa mãn cùng các phương trình, @eq:varp-geodesic-equation và @prop:geo-equations. Phần 1 của @prop:varp-free-motion là @prop:geo-constant-speed, và @ex:varp-great-circles là @prop:geo-sphere.

Năng lượng của một đường cong trong @def:geo-energy là tác dụng của ta với $U = 0$. Biến phân thứ nhất của độ dài (@thm:geo-first-variation) là trường hợp $L = \lvert v \rvert_g$ của @thm:varp-first-variation, viết bằng đạo hàm hiệp biến. G3 đã chứng minh nhiều hơn việc các đường cong ấy là dừng. Các đường cong ngắn nhất là các đường trắc địa (@prop:geo-shortest-is-geodesic), và một mẩu ngắn của một đường trắc địa là đường cong ngắn nhất giữa hai đầu của nó (@thm:geo-locally-shortest). Đây là điều tương tự với phần 1 của @prop:varp-short-minimum, nơi dao động tử có tác dụng nhỏ nhất trong thời gian ngắn.

Một [[exponential-map|ánh xạ mũ]] của @def:geo-exponential-map đưa một vận tốc $\mathbf{w}$ tại $\mathbf{p}$ đến vị trí của chuyển động tự do tại thời điểm $1$. Trên mặt cầu đơn vị, mọi đường trắc địa từ $\mathbf{p}$ gặp lại nhau tại $-\mathbf{p}$ sau độ dài $\pi$, như mọi chuyển động của dao động tử từ $0$ gặp nhau tại $0$ sau thời gian $\pi$. G8 gọi những điểm như vậy là các điểm liên hợp. Nó chứng minh rằng một đường trắc địa không là đường cong ngắn nhất sau điểm liên hợp đầu tiên của nó, trên các đa tạp Riemann có số chiều bất kỳ.
