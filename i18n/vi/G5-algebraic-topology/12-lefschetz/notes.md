---
title: "Ghi chú"
source: content/G5-algebraic-topology/12-lefschetz/notes.md
source_hash: "b03141cf"
translator: agent
reviewed_by: ""
---

## Lịch sử

Brouwer chứng minh năm 1911 rằng mỗi ánh xạ từ một hình cầu đóng vào chính nó có một điểm bất động [@brouwer1911], bằng bậc mà ông định nghĩa trong cùng bài báo đó. Trong công trình ấy, ông cũng xấp xỉ các ánh xạ liên tục bằng các ánh xạ đơn hình. Alexander dùng xấp xỉ đơn hình năm 1915 [@alexander1915] để chứng minh rằng các số Betti của một phức chỉ phụ thuộc vào không gian của nó. Định lý của Mục 12.3 là dạng phương pháp của họ được trình bày trong các sách ngày nay.

Lefschetz chứng minh định lý của ông năm 1926 cho các đa tạp đóng định hướng được [@lefschetz1926]. Ông đếm các điểm bất động như các giao điểm của đồ thị của $f$ với đường chéo của $M \times M$, và tính số giao đó bằng các vết trên đồng điều. Hopf chứng minh công thức vết của @thm:lef-hopf-trace năm 1929 [@hopf1929], và nhờ nó mở rộng định lý cho mọi đa diện hữu hạn, theo con đường của Mục 12.4. Hai năm trước đó, ông đã chứng minh rằng tổng các chỉ số của một trường vectơ trên một đa tạp đóng bằng đặc trưng Euler [@hopf1927].

Artin và Mazur đưa ra hàm zeta của các điểm tuần hoàn của một ánh xạ năm 1965 [@artin1965]. Smale đặt câu hỏi năm 1967 liệu hàm đó có hữu tỉ với các vi phôi thỏa mãn Tiên đề A của ông không [@smale1967], và Manning chứng minh năm 1971 rằng nó hữu tỉ [@manning1971]. Với các ánh xạ tuyến tính của mặt xuyến, các số Lefschetz của Mục 12.7 đã cho một hàm hữu tỉ.

## Đi tiếp từ đây

Chỉ số điểm bất động là dạng địa phương của định lý. Với một điểm bất động cô lập, nó là một bậc địa phương, và tổng của nó trên các điểm bất động của $f$ là $L(f)$. Định lý của Hopf về trường vectơ là trường hợp một ánh xạ gần ánh xạ đồng nhất, như mệnh đề đảo được dẫn sau @thm:lef-euler gợi ý. Trên một đa tạp đóng, số Lefschetz là số giao của đồ thị với đường chéo, đó là quan điểm trong chứng minh của chính Lefschetz. Đối ngẫu Poincaré (@thm:pdual-closed) và dạng giao (@def:pdual-intersection-form) làm điều này trở nên chính xác. Số Nielsen của Mục 12.5 là khởi đầu của một lý thuyết về số điểm bất động nhỏ nhất trong một lớp đồng luân.

Trong Mathlib [@mathlib2026], một điểm bất động là `Function.IsFixedPt`, tập các điểm bất động là `Function.fixedPoints`, và một điểm tuần hoàn là `Function.IsPeriodicPt`, với `Function.minimalPeriod` cho chu kỳ nhỏ nhất của nó. Công thức $\det A = a d - b c$ của một ma trận $2 \times 2$ là `Matrix.det_fin_two`, được @exr:lef-lean-cat dùng cho ánh xạ con mèo. Xấp xỉ đơn hình, số Lefschetz và các định lý điểm bất động của Brouwer và Lefschetz chưa có trong Mathlib.

## Sách khác

Hatcher [@hatcher2002, Section 2.C] chứng minh định lý bằng xấp xỉ đơn hình và công thức vết, như chương này làm, và phụ lục của ông chứng minh rằng một đa tạp compact là một co rút của một phức đơn hình hữu hạn. Brown [@brown1971] trình bày chỉ số điểm bất động và số Nielsen của Mục 12.5.
