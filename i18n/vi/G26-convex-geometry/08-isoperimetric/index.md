---
title: "Bất đẳng thức đẳng chu và phép đối xứng hóa"
source: content/G26-convex-geometry/08-isoperimetric/index.md
source_hash: "aeb1b6fa"
translator: agent
reviewed_by: ""
---

Một sợi dây có độ dài $L$ bao quanh một miền có diện tích $A$ trong mặt phẳng. Khi đó $L^2 \ge 4\pi A$, và dấu bằng chỉ xảy ra với đường tròn (@fig:isym-dido). Trong không gian, một vật thể có thể tích $V$ và diện tích mặt $S$ thỏa mãn $S^3 \ge 36\pi V^2$, và dấu bằng chỉ xảy ra với hình cầu. Đó là các bất đẳng thức đẳng chu. Tập sách G3 chứng minh trường hợp phẳng cho các đường cong. Chương này chứng minh bất đẳng thức trong $\mathbb{R}^n$ cho mọi vật thể lồi, rồi cho các tập compact.

::: figure fig:isym-dido {fig=g26-isym-dido width=0.9}
Bốn đường cong đóng có độ dài $1$: một hình chữ nhật có các cạnh $0.4$ và $0.1$, một hình vuông, một lục giác đều và một đường tròn. Các số là diện tích bên trong chúng, $0.0400$, $0.0625$, $0.0722$ và $0.0796$.
:::

Diện tích mặt của một vật thể lồi là số $S(K) = nV(K[n-1], B)$ của Chương 6. Trước hết ta chứng minh rằng số này là diện tích của biên theo ba nghĩa: tổng diện tích các mặt tối đa của một đa diện lồi, dung lượng Minkowski, và độ đo Hausdorff của biên. Sau đó bất đẳng thức suy ra từ bất đẳng thức thứ nhất của Minkowski trong hai dòng. Chứng minh thứ hai dùng phép đối xứng hóa Steiner. Mỗi phép đối xứng hóa giữ nguyên thể tích và không làm tăng diện tích mặt, và một dãy phép đối xứng hóa được chọn thích hợp đưa mỗi vật thể về một hình cầu.

Cũng các công cụ đó cho bất đẳng thức đẳng kính, so sánh thể tích với đường kính, và bất đẳng thức Urysohn, so sánh thể tích với bề rộng trung bình. Trong mặt phẳng, bất đẳng thức Bonnesen chặn hiệu của bán kính ngoại tiếp và bán kính nội tiếp bởi $L^2 - 4\pi A$. Với các đa diện lồi có các pháp tuyến của mặt tối đa cho trước, định lý Lindelöf tìm ra đa diện lồi tốt nhất: đó là đa diện lồi có mọi mặt tối đa tiếp xúc với một hình cầu. Mục cuối phát biểu kết quả sắc của Fusco, Maggi và Pratelli cho các tập gần một hình cầu.

## Mục tiêu

Sau chương này bạn có thể:

- tính diện tích mặt của các đa diện lồi, các hình trụ và các vật thể khác, và liên hệ nó với dung lượng Minkowski và độ đo Hausdorff của biên;
- chứng minh bất đẳng thức đẳng chu cho các vật thể lồi và cho các tập compact, và tìm trường hợp dấu bằng xảy ra;
- tính các ảnh đối xứng hóa Steiner và chứng minh các tính chất của chúng, và chứng minh rằng các phép đối xứng hóa đưa một vật thể về một hình cầu;
- chứng minh bất đẳng thức đẳng kính và bất đẳng thức Urysohn, và so sánh các cận cho tam giác và tứ diện;
- chứng minh bất đẳng thức Bonnesen cho các vật thể lồi trong mặt phẳng;
- tìm đa diện lồi có các pháp tuyến của mặt tối đa cho trước và có diện tích mặt nhỏ nhất so với thể tích của nó;
- phát biểu bất đẳng thức đẳng chu định lượng và tính độ bất đối xứng Fraenkel của các tập đơn giản.

## Kiến thức cần có

Từ Chương 1 bạn cần điểm gần nhất, các siêu phẳng tựa và bao lồi của một tập compact (@prop:cvxh-nearest, @thm:cvxh-support, @cor:cvxh-hull-compact). Từ Chương 2 bạn cần bề rộng, hàm tựa, khoảng cách giữa các vật thể, định lý chọn Blaschke, tính liên tục của thể tích và phép xấp xỉ bằng đa diện lồi (@def:cbod-width, @thm:cbod-support, @prop:cbod-metric, @thm:cbod-blaschke, @prop:cbod-volume, @thm:cbod-polytopes). Từ Chương 3 bạn cần các mặt tối đa và định lý Minkowski-Weyl (@thm:pltp-facets, @thm:pltp-main). Từ Chương 5 bạn cần dung lượng Minkowski và bất đẳng thức Brunn-Minkowski cùng trường hợp dấu bằng xảy ra của nó (@def:brmk-content, @prop:brmk-content, @thm:brmk-compact, @thm:brmk-equality). Từ Chương 6 bạn cần các quy tắc cho thể tích hỗn hợp, bất đẳng thức thứ nhất của Minkowski và công thức Steiner (@thm:mixv-rules, @lem:mixv-first-variation, @thm:mixv-first, @thm:mixv-steiner, @def:mixv-quermassintegral).

Từ N6 bạn cần độ đo Hausdorff (@def:haus-measure, @thm:haus-properties, @prop:haus-lipschitz), các phép quay của độ đo Lebesgue (@prop:cvar-rotation) và định lý Tonelli (@thm:fub-tonelli). Một bài tập dùng tính trù mật của các đa thức lượng giác trong N3 (@cor:sw-trigonometric) và định lý Green trong N2 (@thm:green-elementary).

Trong cả chương, $n \ge 2$. Khi $n = 1$, một vật thể lồi là một đoạn thẳng hoặc một điểm, biên của nó có nhiều nhất hai điểm, và không có gì để so sánh.
