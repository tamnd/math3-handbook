---
title: "Bất đẳng thức đẳng chu"
source: content/N20-geometric-measure-theory/07-sharp-isoperimetry/index.md
source_hash: "9ef71990"
translator: agent
reviewed_by: ""
---

Trong mọi hình phẳng có biên cùng độ dài, hình tròn có diện tích lớn nhất. Trong mọi vật thể có cùng thể tích, hình cầu có diện tích mặt ngoài nhỏ nhất. @fig:isop-opening cho thấy năm hình có cùng một độ dài. Chương này chứng minh định lý cho mọi tập đo được trong $\mathbb{R}^n$, và chứng tỏ rằng chỉ có hình cầu là tốt nhất.

::: figure fig:isop-opening {fig=n20-isop-opening width=0.95}
Bốn đa giác đều và một hình tròn. Mỗi biên có độ dài $2\pi$. Các số là diện tích, và chúng tăng dần đến diện tích $\pi = 3.142$ của hình tròn.
:::

Có nhiều cách chứng minh, và mỗi cách có những ứng dụng khác. Phép đối xứng hóa làm cho một tập đều đặn hơn theo từng bước. Một ánh xạ giữa hai tập đưa bất đẳng thức này về bất đẳng thức giữa trung bình cộng và trung bình nhân. Tổng của các tập cho nó dưới dạng một đạo hàm. Từ định lý này, ta được hằng số tốt nhất trong một bất đẳng thức Sobolev và hình dạng tốt nhất của một cái trống.

## Mục tiêu

Sau chương này bạn có thể:

- đối xứng hóa một tập theo một hướng, và so sánh hai chu vi;
- tính ánh xạ Knothe giữa hai hàm mật độ;
- chứng minh bất đẳng thức đẳng chu với hằng số tốt nhất, và tìm mọi tập có dấu bằng;
- chứng minh các bất đẳng thức Brunn-Minkowski và Prékopa-Leindler;
- đi từ một bất đẳng thức cho các tập đến một bất đẳng thức cho các hàm nhờ công thức đối diện tích;
- so sánh một hàm với bản sắp xếp lại đối xứng của nó, và chứng minh bất đẳng thức Faber-Krahn;
- tính biến phân bậc nhất của chu vi, khi có và khi không có ràng buộc về thể tích;
- tìm hình dạng tốt nhất cho một chu vi phụ thuộc vào hướng;
- tính các phép đối xứng hóa của đa giác và trị riêng thứ nhất của một đa giác.

## Kiến thức cần có

Từ N6: định lý Tonelli và công thức bánh nhiều tầng (@thm:fub-tonelli, @prop:fub-layer-cake), các định lý hội tụ (@thm:mct-monotone, @thm:mct-dominated, @thm:mct-fatou), bất đẳng thức Hölder (@thm:lsp-holder), và tọa độ cực (@thm:cvar-polar). Từ N2: bất đẳng thức giữa trung bình cộng và trung bình nhân (@prop:lag-am-gm). Từ N3: định lý hàm ngược và định lý hàm ẩn (@thm:bder-inverse-function, @thm:bder-implicit-function). Từ N11: các không gian Sobolev (@def:esb-sobolev-space, @prop:esb-local-approximation, @thm:esb-complete) và trị riêng (@thm:eei-spectrum). Từ N7: giới hạn yếu (@thm:wtop-reflexive-ball, @cor:wtop-lower-semicontinuous).

Từ Chương 1: biến phân toàn phần của một độ đo vectơ (@thm:hcov-vector-riesz). Từ Chương 3: các tập mức và các ống (@prop:arco-level-sets, @prop:arco-tubes). Từ Chương 6: chu vi và tính nửa liên tục của nó (@def:fper-perimeter, @prop:fper-semicontinuous), các tập trơn ở gần một tập (@cor:fper-smooth-sets), công thức đối diện tích (@thm:fper-coarea), và định lý cấu trúc (@thm:fper-degiorgi).

Ký hiệu là ký hiệu của Chương 6. Nói riêng, $|E|$ là thể tích, $P(E)$ là chu vi, $\nu_E$ là pháp tuyến ngoài trên biên rút gọn $\partial^*E$, và $\rho_\varepsilon$ là một hàm làm trơn. Trong chương này $n \ge 2$, trừ khi có nói khác. Biên của hình cầu đơn vị có diện tích $n \omega_n$, nên $P(B(x, r)) = n \omega_n r^{n-1}$.
