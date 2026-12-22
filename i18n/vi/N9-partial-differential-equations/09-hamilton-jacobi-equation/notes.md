---
title: "Ghi chú"
source: content/N9-partial-differential-equations/09-hamilton-jacobi-equation/notes.md
source_hash: "95d9d943"
translator: agent
reviewed_by: ""
---

## Lịch sử

Lagrange đưa các phương trình cấp một tuyến tính và phi tuyến về các phương trình vi phân thường trong những năm 1770 [@lagrange1779]. Charpit tìm ra một phương pháp tổng quát cho hai biến trong một bài báo năm 1784 không được in. Monge nhìn thấy hình học của các hình nón, các dải và các đường đặc trưng đằng sau các công thức. Demidov kể lại lịch sử này [@demidov1982]. Phương trình Clairaut xuất phát từ một công trình cho năm 1734 [@clairaut1734].

Hamilton bắt đầu từ quang học. Công trình năm 1828 của ông mô tả một hệ tia bằng một hàm duy nhất có các mặt mức vuông góc với các tia [@hamilton1828]. Đây là phương trình eikonal (@exr:phj-hamilton1828).

Công thức cực tiểu có nguồn gốc từ việc nghiên cứu sóng xung kích. Hopf giải $u_t + uu_x = \mu u_{xx}$ năm 1950 và cho $\mu$ dần tới $0$ [@hopf1950]. Lax đưa ra công thức cho một luật bảo toàn vô hướng với thông lượng lồi năm 1957 [@lax1957], và Hopf xử lý phương trình Hamilton-Jacobi nhiều biến năm 1965 [@hopf1965]. Năm 1983, Crandall và Lions tìm ra khái niệm nghiệm dùng được mà không cần tính lồi [@crandalllions1983].

## Đi tiếp từ đây

Với $n = 1$, độ dốc $w = u_x$ của một nghiệm của $u_t + H(u_x) = 0$ thỏa mãn luật bảo toàn $w_t + H(w)_x = 0$. Một điểm gãy của $u$ là một bước nhảy của $w$, tức là một sóng xung kích. Chương 10 bắt đầu từ nhận xét này: công thức Hopf-Lax cho nghiệm của luật bảo toàn, và tính nửa lõm trở thành điều kiện chọn ra nghiệm đó. N11 định nghĩa nghiệm yếu của các phương trình cấp hai. N17 có lý thuyết nghiệm nhớt.

## Sách khác

[@evans2010, Sections 3.1 to 3.3] trình bày bao hình, đường đặc trưng và công thức Hopf-Lax, và chứng minh tính duy nhất của chúng ta đi theo kế hoạch của chứng minh ở đó. [@john1982, Chapter 1] có hình học của các dải và các hình nón trong hai biến. [@couranthilbert1962, Chapter II] là một trình bày dài về lý thuyết cổ điển, với các tích phân đầy đủ và các đường tiêu.

Mathlib chưa có lý thuyết về các phương trình phi tuyến cấp một [@mathlib2026]. Nó chứa hai công cụ khó chứng minh bằng tay nhất. Định lý Rademacher là `LipschitzWith.ae_differentiableAt`, trong mọi số chiều hữu hạn. Ánh xạ ngược địa phương trong chứng minh của @thm:phj-local là `HasStrictFDerivAt.toOpenPartialHomeomorph`.
