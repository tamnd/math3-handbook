---
title: Ghi chú
source: content/G3-curves-and-surfaces/02-global-plane-curves/notes.md
source_hash: "77ec2cce"
translator: agent
reviewed_by: ""
---

## Lịch sử

Bất đẳng thức đẳng chu là kết quả lâu đời nhất của chương. Adolf Hurwitz đưa ra chứng minh bằng chuỗi Fourier năm 1902 [@hurwitz1902] (@exr:gpc-wirtinger, @exr:gpc-hurwitz-paper). Ông chứng minh bất đẳng thức trước hết cho các đường cong lồi, rồi cho mọi đường cong đóng cầu trường được, với dấu bằng chỉ xảy ra cho đường tròn. Chứng minh của @thm:gpc-isoperimetric so sánh đường cong với một đường tròn nằm giữa hai đường thẳng song song. Nó theo Erhard Schmidt, như trong [@docarmo2016, Section 1-7].

Syamadas Mukhopadhyaya chứng minh năm 1909 rằng một đường cong đóng lồi có ít nhất bốn đỉnh [@mukhopadhyaya1909]. Adolf Kneser mở rộng định lý cho mọi đường cong đóng đơn năm 1912. Robert Osserman đưa ra chứng minh ngắn bằng đường tròn bao nhỏ nhất năm 1985 [@osserman1985] (@exr:gpc-four-vertex-survey). Điều ngược lại được Herman Gluck chứng minh năm 1971 cho các hàm độ cong dương. Björn Dahlberg chứng minh nó trong trường hợp tổng quát năm 1997. Ông mất tháng 1 năm 1998, và bài báo của ông được công bố năm 2005 [@dahlberg2005]. Bài tổng quan của DeTurck, Gluck, Pomerleano và Vick kể lại câu chuyện này [@deturck2006].

Werner Fenchel chứng minh năm 1929 rằng một đường cong đóng trong không gian có độ cong toàn phần ít nhất là $2\pi$, với dấu bằng chỉ xảy ra cho các đường cong lồi phẳng [@fenchel1929]. István Fáry năm 1949 và John Milnor năm 1950 chứng minh độc lập rằng một đường cong bị thắt nút có độ cong toàn phần lớn hơn $4\pi$ [@fary1949; @milnor1950].

Heinz Hopf công bố chứng minh định lý quay tiếp tuyến của ông năm 1935 [@hopf1935] (@exr:gpc-hopf-paper). Ông ghi công định lý cho Riemann và nêu tên G. N. Watson cho phát biểu tường minh đầu tiên kèm chứng minh, năm 1916. Ánh xạ cát tuyến của @lem:gpc-secant và việc xuất phát tại một điểm thấp nhất là của Hopf. Hassler Whitney chứng minh năm 1937 rằng chỉ số quay là bất biến duy nhất của đồng luân chính quy [@whitney1937] (@exr:gpc-whitney-paper). Ông nói rằng W. C. Graustein gợi ý định lý và chứng minh của nó, nên định lý mang tên cả hai người.

## Hướng phát triển

Chương 8 định nghĩa độ cong trắc địa của một đường cong trên một mặt, tương tự của $\kappa_s$. Chương 9 mở rộng định lý quay tiếp tuyến cho một đa giác cong trong một mảnh mặt. Ở đó tích phân của độ cong trắc địa và các góc ngoài có tổng bằng $2\pi$ trừ tích phân của độ cong Gauss. Đây là định lý Gauss-Bonnet địa phương, và @thm:gpc-hopf-piecewise là trường hợp phẳng của nó. Chương 10 biến tổng trên cả một mặt thành đặc trưng Euler. Chỉ số quay và số vòng quấn là bậc của các ánh xạ vào một đường tròn, và tô pô tổng quát hóa chúng thành bậc của một ánh xạ giữa các đa tạp đóng.

## Sách khác

[@docarmo2016, Section 1-7] phát biểu định lý quay tiếp tuyến và chứng minh bất đẳng thức đẳng chu, bằng chứng minh của Schmidt, cùng định lý bốn đỉnh cho các đường cong lồi. [@pressley2010, Chapter 3] chứng minh bất đẳng thức đẳng chu bằng bất đẳng thức Wirtinger, như trong @exr:gpc-wirtinger, và định lý bốn đỉnh. Mathlib có các tích phân `integral_cos` và `integral_sin` của @exr:gpc-lean, nhưng không có độ cong của đường cong và không có chỉ số quay [@mathlib2026].
