---
title: "Cân bằng Nash bằng điểm bất động: Brouwer, Kakutani và Sperner"
source: content/C21-game-theory/03-nash-fixed-points/index.md
source_hash: "54c4e6ae"
translator: agent
reviewed_by: ""
---

Mọi trò chơi hữu hạn đều có một cân bằng Nash. Chương này chứng minh sự kiện đó từ đầu, không dùng tôpô nào ngoài các tập compact trong $\mathbb{R}^d$. Việc các người chơi tìm các phản ứng tốt hơn trở thành một ánh xạ liên tục từ tập các bộ chiến lược hỗn hợp vào chính nó, và một cân bằng là một điểm bất động của ánh xạ này. Điểm bất động tồn tại theo định lý điểm bất động Brouwer, và định lý Brouwer suy ra từ một bổ đề về các nhãn trên một lưới. @fig:nfix-opening vẽ ánh xạ đó cho trò khớp đồng xu, với điểm bất động duy nhất của nó tại cân bằng.

::: figure fig:nfix-opening {fig=c21-nfix-opening width=0.6}
Ánh xạ Nash của trò khớp đồng xu. Điểm $(p, q)$ cho xác suất đưa ra mặt ngửa của hai người chơi. Mỗi mũi tên đi từ $(p, q)$ về phía ảnh của nó, với độ dài bằng một nửa. Các mũi tên quay theo chiều kim đồng hồ quanh điểm bất động duy nhất $(\frac12, \frac12)$.
:::

Chuỗi chứng minh ngắn. Bổ đề Sperner nói rằng một phép gán nhãn trên một lưới mịn trong một đơn hình có một ô nhỏ mang đủ mọi nhãn, và một đường đi qua các cửa từ ô này sang ô khác tìm ra ô đó. Một phép lấy giới hạn cho định lý Brouwer với mọi tập lồi compact, và khi đó ánh xạ Nash cho định lý Nash. Với các trò chơi có vô hạn chiến lược, các phản ứng tốt nhất lập thành một ánh xạ đa trị, và định lý điểm bất động Kakutani cho các cân bằng của các trò chơi lõm, như cạnh tranh Cournot có giới hạn công suất. Đường đi qua các cửa cũng là một thuật toán, và các mục cuối cho biết thuật toán đó tốn bao nhiêu và trò chơi Hex ẩn chứa cùng định lý đó như thế nào.

## Mục tiêu

Sau chương này bạn có thể:

- chứng minh bổ đề Sperner trên lưới các ô Kuhn, và đi theo đường đi qua các cửa của nó bằng tay;
- chứng minh định lý điểm bất động Brouwer cho các tập lồi compact trong $\mathbb{R}^d$;
- viết ra ánh xạ Nash của một trò chơi, và chứng minh rằng các điểm bất động của nó là các cân bằng Nash;
- kiểm tra một ánh xạ đa trị có đồ thị đóng hay không, có nửa liên tục trên và nửa liên tục dưới theo Berge hay không, và áp dụng định lý cực đại;
- chứng minh định lý điểm bất động Kakutani, và áp dụng nó cho các trò chơi lõm;
- tính một điểm bất động xấp xỉ bằng đường đi qua các cửa, và nói vì sao trong trường hợp xấu nhất không phương pháp nào làm tốt hơn nhiều.

## Kiến thức cần có

Từ C4 bạn cần các tập lồi, định lý Carathéodory (@thm:cvxs-caratheodory), đơn hình $\Delta_n$ của @eq:cvxs-simplex và phép chiếu lên một tập lồi đóng cùng với cận Lipschitz của nó (@thm:cvxs-projection, @prop:cvxs-nonexpansive). Từ N2 bạn cần các tập compact trong $\mathbb{R}^d$ (@thm:heine-borel, @thm:bolzano-weierstrass-rn) và định lý giá trị cực trị và tính liên tục đều trên các tập đó (@thm:extreme-value-rn, @thm:uniform-continuity-rn). Từ Chương 1 bạn cần các trò chơi hữu hạn, các chiến lược hỗn hợp và các cân bằng Nash (@def:sgam-nash-equilibrium, @prop:sgam-multilinear), và từ Chương 2 bạn cần các hàm tựa lõm (@def:zsum-semicontinuous). Ở @sec:nfix-sperner, một vài sự kiện về hoán vị và đồ thị từ D1 sẽ có ích.
