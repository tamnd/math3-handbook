---
title: Ghi chú
source: content/G3-curves-and-surfaces/07-theorema-egregium/notes.md
source_hash: "53b46a9a"
translator: agent
reviewed_by: ""
---

## Lịch sử

Cuốn Disquisitiones năm 1827 của Gauss chứa định lý của chương này [@gauss1827]. Trong Mục 11 ông viết số đo độ cong qua $E$, $F$, $G$ và các đạo hàm cấp một và cấp hai của chúng (@exr:egr-gauss1827). Trong Mục 12 ông nhận xét rằng công thức chỉ cần biểu thức của phần tử đường, không cần tọa độ của các điểm trong không gian. Nếu một mặt được trải lên một mặt khác, các phần tử tương ứng có cùng độ dài, nên $E$, $F$, $G$ trùng nhau. Lời của ông là “Formula itaque art. praec. sponte perducit ad egregium Theorema.” Công thức của mục trước như vậy tự nó dẫn tới một định lý tuyệt vời nhất. Bằng tiếng Latin của ông, định lý viết “Si superficies curva in quamcunque aliam superficiem explicatur, mensura curvaturae in singulis punctis invariata manet”. Nghĩa là, nếu một mặt cong được trải lên một mặt bất kỳ khác, số đo độ cong tại mỗi điểm vẫn giữ nguyên. Ông nói thêm rằng độ cong toàn phần của mỗi phần hữu hạn cũng giữ nguyên, và các mặt trải được lên mặt phẳng, trường hợp duy nhất mà các nhà hình học đã nghiên cứu, chỉ là một trường hợp đặc biệt.

Francesco Brioschi tìm ra dạng định thức @eq:egr-brioschi vào năm 1852, trong một lá thư ngắn gửi Barnaba Tortolini [@brioschi1852]. Ông đã nghiên cứu định thức và thấy rằng quy tắc nhân hai định thức cho trực tiếp biểu thức của Gauss (@exr:egr-brioschi1852). Các ký hiệu Christoffel mang tên Elwin Christoffel, người đưa chúng vào năm 1869 cho các dạng toàn phương với số biến bất kỳ.

Các phương trình Codazzi và Mainardi có ba người phát hiện. Karl Peterson tìm ra chúng trong luận án của ông ở Dorpat năm 1853, luận án này không được biết đến trong nhiều thập kỷ. Gaspare Mainardi công bố chúng năm 1856 [@mainardi1856]. Delfino Codazzi dùng chúng trong lời giải của ông cho câu hỏi về các mặt áp được lên nhau mà Viện Hàn lâm Paris đặt ra cho giải thưởng năm 1860, và ông in chúng cùng một cách dẫn đầy đủ năm 1868 [@codazzi1868]. Ở cuối công trình đó ông ghi rằng Ossian Bonnet đã công bố các phương trình cho tọa độ trực giao, với một chứng minh hình học, năm 1863 (@exr:egr-codazzi1868). Công trình của Bonnet về các mặt áp được lên nhau ra đời thành hai phần năm 1865 và 1867 [@bonnet1867]. Trong đó ông chứng minh rằng hai dạng thỏa mãn các phương trình Gauss và Codazzi-Mainardi xác định mặt sai khác vị trí của nó trong không gian (@exr:egr-bonnet1867).

Ferdinand Minding hỏi năm 1839 làm thế nào để quyết định hai mặt cho trước có uốn được thành nhau hay không [@minding1839]. Độ cong bằng nhau tại các điểm tương ứng là cần thiết theo Theorema Egregium. @prop:egr-same-k-not-isometric cho thấy điều đó không đủ, và Chương 12 chứng minh câu trả lời của Minding cho các mặt có độ cong hằng. Riemann đưa quan điểm nội tại của @sec:egr-intrinsic lên số chiều bất kỳ trong bài giảng năm 1854 của ông về các giả thuyết của hình học.

## Đi tiếp từ đây

Chương 8 dùng các ký hiệu Christoffel trong phương trình đường trắc địa. Chúng là nội tại, nên đường trắc địa cũng nội tại, và Chương 8 chứng minh rằng mọi mặt với $K = 0$ đẳng cự địa phương với mặt phẳng. Chương 9 và 10 tích phân $K$ trên các miền và trên các mặt compact trong định lý Gauss-Bonnet. Vì $\iint K\,dA$ là nội tại, đặc trưng Euler mà nó đo cũng vậy. Chương 11 làm việc với mặt cực tiểu trong tọa độ đẳng nhiệt, nơi @eq:egr-isothermal cho độ cong của chúng. Chương 12 dùng các phương trình Codazzi-Mainardi để chứng minh rằng một mặt compact có độ cong hằng là mặt cầu, và dùng định lý Bonnet để biến phương trình $\theta_{uv} = \sin\theta$ thành các mặt với $K = -1$. Trong G8 độ cong Gauss trở thành tensor độ cong Riemann của một đa tạp Riemann. Khi đó phương trình Gauss so sánh độ cong của một đa tạp con với độ cong của không gian bao quanh nó, và phương trình Codazzi mô tả dạng thứ hai thay đổi ra sao.

## Sách khác

[@docarmo2016, Section 4-3] dẫn ra các ký hiệu Christoffel, phương trình Gauss và các phương trình Codazzi-Mainardi, và chứng minh Theorema Egregium. Phụ lục của Chương 4 chứng minh định lý Bonnet, kể cả phần tồn tại. [@pressley2010, Chapter 10] chứng minh các phương trình Gauss và Codazzi-Mainardi cùng Theorema Egregium, và bàn về các mặt có độ cong Gauss hằng. Mathlib có khai triển của một định thức $3 \times 3$ là `Matrix.det_fin_three` và quy tắc nhân `Matrix.det_mul`, chính là quy tắc mà Brioschi đã dùng [@mathlib2026]. Nó không phát biểu Theorema Egregium.
