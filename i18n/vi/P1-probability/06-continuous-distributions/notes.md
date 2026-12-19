---
title: Ghi chú
source: content/P1-probability/06-continuous-distributions/notes.md
source_hash: "c10cdaaf"
translator: agent
reviewed_by: ""
---

## Lịch sử

Đường cong chuẩn xuất hiện lần đầu như một phép xấp xỉ. Năm 1733, Abraham de Moivre chỉ ra rằng các xác suất nhị thức của nhiều lần tung một đồng xu cân đối nằm gần một đường cong có dạng $e^{-x^2/2}$. Ông in kết quả này trong các lần tái bản sau của cuốn sách của ông về may rủi [@demoivre1756]. Chương 11 chứng minh kết quả của ông như một trường hợp của định lý giới hạn trung tâm. Năm 1809, Carl Friedrich Gauss lấy chính đường cong đó làm phân phối của sai số đo đạc, và từ đó suy ra phương pháp bình phương tối thiểu để tính quỹ đạo các hành tinh [@gauss1809]. Stephen Stigler (1986) kể lại lịch sử này một cách chi tiết [@stigler1986].

Năm 1860, James Clerk Maxwell áp dụng phân phối này cho các phân tử khí [@maxwell1860]. @exr:cl-maxwell đi theo lập luận của ông.

Karl Pearson tìm ra phân phối khi bình phương năm 1900, như phân phối của đại lượng mà ông dùng để đo độ phù hợp giữa các số đếm quan sát được và các số đếm kỳ vọng [@pearson1900]. Năm 1908, William Gosset, người viết dưới bút danh Student, tìm ra phân phối của thống kê t cho các mẫu nhỏ [@student1908]. Phân phối Cauchy có trước tên gọi của nó. Stephen Stigler (1974) chỉ ra rằng Siméon Denis Poisson đã gặp nó năm 1824 [@stigler1974]. Augustin Cauchy nghiên cứu nó năm 1853, như cùng bài báo đó cho thấy [@stigler1974].

Về mô phỏng, George Box và Mervin Muller (1958) đưa ra phép biến đổi biến hai số ngẫu nhiên đều thành hai số chuẩn [@box1958]. Luc Devroye (1986) viết công trình kinh điển về các phương pháp lấy mẫu từ các phân phối cho trước [@devroye1986].

## Đi tiếp từ đây

Chương 7 chứng minh rằng tổng của các biến mũ độc lập có phân phối gamma, tổng của các biến chuẩn độc lập có phân phối chuẩn, và chứng minh @eq:cl-beta-gamma. Chương 11 chứng minh định lý giới hạn trung tâm, giải thích vì sao phân phối chuẩn có mặt ở khắp nơi. Chương 13 chứng minh các phương pháp của @sec:cl-sampling.

## Đọc thêm

William Feller (1968) trình bày phép xấp xỉ chuẩn và các cận của đuôi chuẩn trong Chương VII của tập một [@feller1968]. Geoffrey Grimmett và David Stirzaker (2020) trình bày mọi phân phối của chương này, với nhiều bài toán [@grimmett2020]. Joseph Blitzstein và Jessica Hwang (2019) kể một câu chuyện cho mỗi phân phối [@blitzstein2019]. Charles Grinstead và Laurie Snell (1997) mô phỏng các phân phối [@grinstead1997].

## Lean

Mathlib định nghĩa mỗi phân phối của chương này như một độ đo trên $\mathbb{R}$. Phân phối chuẩn là `ProbabilityTheory.gaussianReal μ v`, với mật độ `gaussianPDFReal μ v`, trong đó `v` là phương sai (@pit:cl-variance-or-sd). Định lý `integral_gaussianPDFReal_eq_one` chính là @thm:normal-density-integrates (@exr:cl-lean-normal-integrates). Các phân phối khác là `expMeasure r`, `gammaMeasure a r` (cả hai đều dùng cường độ `r`), `betaMeasure α β` và `cauchyMeasure x₀ γ`.
