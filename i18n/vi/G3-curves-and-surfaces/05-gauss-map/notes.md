---
title: "Ghi chú"
source: content/G3-curves-and-surfaces/05-gauss-map/notes.md
source_hash: "c0690d30"
translator: agent
reviewed_by: ""
---

## Lịch sử

Euler khởi đầu lý thuyết về độ cong của mặt trong công trình của ông ở tập kỷ yếu Berlin năm 1760, in năm 1767 [@euler1767b]. Ông cắt một mặt bằng các mặt phẳng chứa pháp tuyến của nó tại một điểm và tìm ra rằng độ cong của các thiết diện có dạng $L + M\cos 2\phi + N\sin 2\phi$. Vậy ba thiết diện xác định mọi thiết diện khác, và các thiết diện có độ cong lớn nhất và nhỏ nhất vuông góc với nhau. Ông viết bán kính của một thiết diện theo bán kính lớn nhất và bán kính nhỏ nhất, và đó là @eq:gmap-euler (@exr:gmap-euler1767).

Meusnier đọc công trình của ông về độ cong của mặt trước Viện Hàn lâm Paris vào tháng Hai năm 1776, và nó được in năm 1785 [@meusnier1785]. Ông ghi công Euler về các thiết diện pháp tuyến và bổ sung các thiết diện xiên. Thiết diện bởi một mặt phẳng lập với mặt phẳng tiếp xúc góc $\omega$ có bán kính $R'\sin\omega$, trong đó $R'$ là bán kính của thiết diện pháp tuyến có cùng tiếp tuyến. Mọi đường tròn này nằm trên một mặt cầu, và đó là @thm:gmap-meusnier (@exr:gmap-meusnier1785). Ông cũng chứng minh rằng mặt cầu là mặt duy nhất có hai bán kính chính bằng nhau tại mọi điểm. Ông tìm ra catenoid và helicoid như những mặt có hai bán kính bằng nhau và ngược dấu, chủ đề mà Chương 11 sẽ tiếp tục.

Charles Dupin là học trò của Monge tại École polytechnique. Trong cuốn Développements de géométrie năm 1813, ông đưa ra chỉ đồ, tức conic trong mặt phẳng tiếp xúc mà bình phương các bán kính của nó là các bán kính cong của các thiết diện pháp tuyến [@dupin1813]. Ông nghiên cứu các tiếp tuyến liên hợp và tìm ra rằng tổng các bán kính cong của chúng là như nhau với mọi cặp (@exr:gmap-dupin1813). Cuốn sách in kèm báo cáo của Institut về nó. Báo cáo ghi nhận rằng các đường sinh của hyperboloid và của paraboloid hyperbolic là các tiệm cận của chỉ đồ. Nó cho biết Monge gọi các điểm có bán kính bằng nhau là điểm rốn. Olinde Rodrigues công bố @thm:gmap-rodrigues năm 1815.

Gauss định nghĩa ánh xạ lên mặt cầu và viết dạng thứ hai bằng các chữ $D$, $D'$, $D''$. Ông tìm ra số đo độ cong như tỉ số diện tích trên mặt cầu và trên mặt [@gauss1827]. Chương 6 bắt đầu từ tỉ số này.

## Hướng phát triển

Chương 6 lấy định thức và nửa vết của toán tử hình dạng, tức độ cong Gauss $K = k_1k_2$ và độ cong trung bình $H = (k_1 + k_2)/2$, và tính chúng cho nhiều mặt. Chương 7 chứng tỏ rằng dạng cơ bản thứ nhất và thứ hai thỏa mãn các phương trình của Gauss và của Codazzi và Mainardi, và rằng chúng xác định mặt sai khác một phép dời hình. Định lý Gauss ở đó nói rằng $K$ chỉ phụ thuộc vào dạng thứ nhất, mặc dù các độ cong chính thì không. Chương 8 dùng độ cong pháp tuyến để định nghĩa đường trắc địa, tức các đường cong có gia tốc vuông góc với mặt. Mặt cực tiểu, với $k_1 + k_2 = 0$ tại mọi điểm, là chủ đề của Chương 11. Trong số chiều cao hơn, toán tử hình dạng của một siêu mặt là một ánh xạ tự liên hợp của mỗi không gian tiếp xúc, và định lý phổ cho các độ cong chính của nó theo cùng một cách.

## Sách khác

[@docarmo2016, Sections 3-2 and 3-3] định nghĩa ánh xạ Gauss, dạng cơ bản thứ hai, độ cong pháp tuyến và các độ cong chính, và tính chúng trong tọa độ địa phương. Sách bao gồm các đường cong chính, các phương tiệm cận, chỉ đồ Dupin và định lý về điểm rốn. [@pressley2010, Chapters 7 and 8] định nghĩa dạng cơ bản thứ hai với cùng dấu như ở đây, và trình bày độ cong pháp tuyến, định lý Euler, định lý Rodrigues và các điểm rốn. Mathlib có các ánh xạ tuyến tính tự liên hợp dưới tên `LinearMap.IsSymmetric`, với các trị riêng thực và một cơ sở trực chuẩn gồm các vectơ riêng, và các trị riêng của ma trận Hermite dưới tên `Matrix.IsHermitian.eigenvalues` [@mathlib2026]. Nó chưa có ánh xạ Gauss hay dạng cơ bản thứ hai của một mặt trong $\mathbb{R}^3$.
