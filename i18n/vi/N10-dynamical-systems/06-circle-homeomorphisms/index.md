---
title: Phép đồng phôi đường tròn và số quay
source: content/N10-dynamical-systems/06-circle-homeomorphisms/index.md
source_hash: "2e3cb8e4"
translator: agent
reviewed_by: ""
---

Hãy đá một con lắc, hay bất kỳ bộ dao động nào có nhịp riêng, vào những thời điểm đều đặn. Nếu bộ dao động đi được phần $\omega$ của chu trình giữa hai cú đá, và mỗi cú đá đẩy pha của nó lên trước hay lùi lại một chút, thì về lâu dài nó đi được bao nhiêu chu trình sau mỗi cú đá? Không có cú đá thì câu trả lời là $\omega$. Có cú đá thì @fig:rotn-opening cho thấy câu trả lời giữ nguyên giá trị hữu tỉ $\frac12$ khi $\omega$ chạy trên cả một khoảng, và giữ nguyên các giá trị $\frac13$, $\frac25$ và mọi phân số khác trên những khoảng nhỏ hơn. Đồ thị của câu trả lời theo $\omega$ là một cầu thang có vô hạn bậc.

::: figure fig:rotn-opening {fig=n10-rotn-opening panels=1 width=0.8}
Số quay $\rho$ của ánh xạ đường tròn $x \mapsto x + \omega + \frac{1}{2\pi} \sin 2\pi x$ theo $\omega \in [0, 1]$, tính tại $1201$ giá trị của $\omega$ từ các quỹ đạo dài $2000$ bước. Hàm này hằng trên một khoảng tại mỗi giá trị hữu tỉ: trên $[0.4630, 0.5370]$ nó bằng $\frac12$, và các bậc tại $\frac13$ và $\frac25$ có độ rộng $0.0306$ và $0.0102$. Các bậc tại $0$ và $1$ có độ rộng $\frac{1}{2\pi} = 0.159$ bên trong $[0, 1]$.
:::

Pha của bộ dao động sống trên một đường tròn, và cú đá xác định một phép đồng phôi của đường tròn. Chương này nghiên cứu những ánh xạ như vậy. Poincaré gắn cho mỗi ánh xạ đó một số, số quay, đo độ quay trung bình dọc theo một quỹ đạo. Số này như nhau cho mọi quỹ đạo, không đổi khi ta đổi tọa độ, và quyết định phần lớn động lực. Khi nó hữu tỉ, ánh xạ có các quỹ đạo tuần hoàn, và mọi quỹ đạo đều dần tới một quỹ đạo như vậy. Khi nó vô tỉ, ánh xạ có dáng điệu như phép quay theo số này, sai khác một phép đổi tọa độ đơn điệu. Denjoy đã chứng minh rằng khi đó một ánh xạ đủ trơn liên hợp với phép quay. Với một họ ánh xạ, số quay xét như một hàm của tham số là một cầu thang quỷ, giống hàm Cantor của N3. Mục cuối nối số quay với các liên phân số của T1.

## Mục tiêu

Sau chương này bạn có thể:

- nâng một đồng phôi đường tròn thành một ánh xạ tăng của đường thẳng, và nhận ra các đồng phôi đường tròn trong họ Arnold và trong góc Prüfer của N4;
- chứng minh rằng số quay tồn tại, tính nó với sai số không quá $1/n$, và dùng tính bất biến của nó qua phép liên hợp và tính liên tục của nó;
- chứng minh rằng một số quay hữu tỉ $p/q$ kéo theo các quỹ đạo tuần hoàn có chu kỳ nguyên tố $q$, được sắp thứ tự như với phép quay, và hút mọi quỹ đạo khác;
- dựng phép nửa liên hợp của Poincaré tới phép quay khi số quay vô tỉ, và mô tả ví dụ của Denjoy có một khoảng lang thang;
- chứng minh định lý Denjoy, rằng một vi phôi $C^2$ có số quay vô tỉ thì liên hợp với phép quay;
- giải thích hiện tượng khóa pha và cầu thang quỷ của họ Arnold, và tính các lưỡi Arnold bằng phương pháp chia đôi;
- liên hệ các lần trở về gần nhất của một phép quay với liên phân số của góc quay.

## Kiến thức cần có

Từ Chương 1 bạn cần phép nâng và bậc của một ánh xạ đường tròn (@def:orb-lift, @prop:orb-lift-exists, @def:orb-degree), các phép quay và các quỹ đạo trù mật của chúng (@thm:orb-irrational-rotation), phép liên hợp (@def:orb-conjugacy) và các tập giới hạn $\omega$ (@def:orb-omega-limit). Từ N4 bạn cần góc Prüfer (@def:strm-pruefer) và phép so sánh các nghiệm (@lem:strm-angle-comparison). Từ N3 bạn cần tập Cantor (@thm:cpt-cantor-set), biến phân toàn phần (@def:bv-variation) và hàm Cantor (@prop:bv-cantor-function). Mục cuối dùng các liên phân số của T1.
