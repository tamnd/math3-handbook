---
title: "Ghi chú"
source: content/G3-curves-and-surfaces/04-first-fundamental-form/notes.md
source_hash: "0d7b8d75"
translator: agent
reviewed_by: ""
---

## Lịch sử

Kết quả lâu đời nhất của chương là diện tích của một chỏm cầu. Trong Về mặt cầu và mặt trụ, Quyển I, Archimedes chứng minh rằng mặt của một hình cầu bằng bốn lần đường tròn lớn nhất của nó (Mệnh đề 33). Ông cũng chứng minh rằng mặt của một phần hình cầu bằng một hình tròn có bán kính là đoạn thẳng từ đỉnh của phần đó đến đường tròn đáy của nó (Mệnh đề 42 và 43) [@heath1897]. Trên mặt cầu đơn vị, đoạn thẳng này có độ dài $\sqrt{2h}$, nên chỏm có diện tích $2\pi h$ như trong @ex:ffm-cap.

Tiếp theo là các bản đồ Trái Đất. Gerardus Mercator công bố bản đồ của ông cho người đi biển năm 1569, và Edward Wright tính khoảng cách giữa các vĩ tuyến của nó năm 1599 bằng cách cộng các secant của các vĩ độ (@exr:ffm-mercator-1569). Năm 1772, Lambert đặt bài toán tổng quát về các bản đồ giữ nguyên góc và các bản đồ giữ nguyên diện tích [@lambert1772]. Ông tìm ra phép chiếu nón bảo giác, với phép chiếu Mercator và phép chiếu nổi là các trường hợp giới hạn của nó. Ông cũng tìm ra phép chiếu bảo toàn diện tích lên mặt trụ và phép chiếu phương vị bảo toàn diện tích của @exr:ffm-lambert.

Năm 1822, Gauss trả lời câu hỏi giải thưởng của hội khoa học Copenhagen bằng một lời giải tổng quát [@gauss1825]. Một ánh xạ đồng dạng với ảnh của nó trong những phần nhỏ nhất đúng khi các hệ số $E$, $F$, $G$ của hai mặt tỉ lệ với nhau. Với đơn vị ảo, ông đưa bài toán về một hàm giải tích tùy ý, đó là phương pháp tọa độ đẳng nhiệt (@exr:ffm-gauss1825). Trong bài báo năm 1827, Gauss viết $a^2 + b^2 + c^2 = E$, cùng với $F$ và $G$, ở Mục 10, và ghi nhận rằng ở đó $A^2 + B^2 + C^2 = EG - F^2$, tức là @eq:ffm-gram [@gauss1827]. Ở Mục 12, ông viết yếu tố đường là $\sqrt{E\,dp^2 + 2F\,dp\,dq + G\,dq^2}$. Ông nhận xét rằng một mặt được trải lên một mặt khác có $E = E'$, $F = F'$, $G = G'$, tức là @thm:ffm-isometry-criterion của chúng ta.

Chỉ đồ của @sec:ffm-maps mang tên Nicolas Auguste Tissot, người đã dùng nó trong nửa sau thế kỷ mười chín để so sánh các phép chiếu bản đồ.

## Hướng phát triển

Chương 5 thêm một dạng toàn phương thứ hai trên $T_{\mathbf{p}}S$, dạng cơ bản thứ hai, đo cách mặt uốn cong trong không gian. Chương 6 kết hợp hai dạng thành độ cong Gauss và độ cong trung bình. Chương 7 chứng minh rằng độ cong Gauss chỉ phụ thuộc vào $E$, $F$, $G$ và các đạo hàm của chúng, nên các phép đẳng cự địa phương giữ nguyên nó. Đó là lý do mặt cầu không đẳng cự địa phương với mặt phẳng và không có bản đồ Trái Đất nào giữ nguyên mọi độ dài. Chương 8 tìm các đường trắc địa, các đường cong của @def:ffm-length ngắn nhất về mặt địa phương. Chương 11 chứng minh @thm:ffm-isothermal-existence cho các mặt cực tiểu và chứng minh rằng họ của @prop:ffm-helicoid-catenoid gồm các mặt cực tiểu. Cuốn về đa tạp bắt đầu từ một dạng cơ bản thứ nhất trên mỗi không gian tiếp xúc, tức một mêtric Riemann, mà không có không gian bao quanh.

## Sách khác

[@docarmo2016, Sections 2-5 and 4-2] định nghĩa dạng cơ bản thứ nhất và diện tích, rồi phép đẳng cự và ánh xạ bảo giác, với tiêu chuẩn theo các hệ số. [@pressley2010, Chapter 6] trình bày độ dài của đường cong, phép đẳng cự, ánh xạ bảo giác và ánh xạ bảo toàn diện tích, và chứng minh định lý Archimedes bằng một ánh xạ từ mặt cầu lên mặt trụ. Mathlib có các phép đẳng cự của không gian mêtric và các ánh xạ tuyến tính bảo giác, cùng định lý đổi biến cho tích phân, nhưng không có dạng cơ bản thứ nhất của một mặt trong $\mathbb{R}^3$ [@mathlib2026].
