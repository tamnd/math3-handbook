---
title: "Ghi chú"
source: content/A10-homological-algebra/12-derived-categories/notes.md
source_hash: "1c4263a2"
translator: agent
reviewed_by: ""
---

## Lịch sử

Sau seminar của mình về đối đồng điều địa phương năm 1961, Grothendieck muốn có một lý thuyết đối ngẫu cho mọi lược đồ, nhưng phần đại số đồng điều cần cho nó chưa tồn tại. Verdier, một học trò của Grothendieck, cung cấp phần đó bằng các phạm trù dẫn xuất và phạm trù tam giác vào năm 1963 [@weibel1999]. Toàn văn luận án được in muộn hơn nhiều [@verdier1996]. Grothendieck viết các ghi chép về đối ngẫu cho một seminar mà Hartshorne tổ chức ở Harvard năm 1963 và 1964. Tập bài giảng của seminar này [@hartshorne1966] trở thành một nguồn đầu tiên quen thuộc về các phạm trù dẫn xuất. Trong seminar về hình học đại số năm 1966 và 1967, Grothendieck dùng các phức hoàn hảo cho một định lý Riemann-Roch tổng quát [@weibel1999].

Năm 1978 Bernstein, Gelfand và Gelfand thấy rằng hai phạm trù abel khác nhau gồm các môđun phân bậc có cùng phạm trù dẫn xuất bị chặn. Vậy tim không được xác định, và đây là một điều bất ngờ [@weibel1999]. Các t-cấu trúc của @def:dcat-t-structure đến từ công trình của Beilinson, Bernstein và Deligne về các bó nghịch [@beilinsonbernsteindeligne1982].

Trong một thời gian dài, phần lớn các tác giả dùng các phức bị chặn ở một phía, vì các giải thức của chúng đã được biết. Năm 1988 Spaltenstein dựng giải thức cho các phức không bị chặn, bằng các phức K-nội xạ, và ghi nhận định nghĩa của các phức này là của J. Bernstein [@spaltenstein1988]. Bökstedt và Neeman lấy ống lồng của ánh xạ từ tôpô và lập nó trong mọi phạm trù tam giác có tổng trực tiếp đếm được, và đó là chứng minh của chúng tôi cho @thm:dcat-unbounded [@bokstedtneeman1993]. Họ viết rằng họ chỉ nghe nói đến công trình của Spaltenstein khi bài báo của chính họ đã được đánh máy xong.

## Đi tiếp từ đây

Chương 13 mở rộng các hàm tử lên các phạm trù dẫn xuất. Chương đó dùng @thm:dcat-injectives và @thm:dcat-unbounded để định nghĩa $\mathbf{R}F$ và $\mathbf{L}F$, và hỏi khi nào hai vành có cùng phạm trù dẫn xuất. Các phức hoàn hảo của @thm:dcat-perfect là công cụ cho câu hỏi đó.

Cuốn sách đang được lên kế hoạch G14 (Đối đồng điều của lược đồ) dùng phạm trù dẫn xuất của các bó môđun trên một lược đồ.

Mathlib [@mathlib2026] định nghĩa `DerivedCategory` là địa phương hóa của các phức tại các tựa đẳng cấu, với mọi phạm trù abel. Mathlib cũng định nghĩa $\operatorname{Ext}$ là một nhóm các cấu xạ giữa các dịch chuyển, nên ở đó @thm:dcat-ext gần với định nghĩa. Các phức K-nội xạ là lớp `CochainComplex.IsKInjective`, và các t-cấu trúc là `CategoryTheory.Triangulated.TStructure`.

## Sách khác

[@gelfandmanin2003] đặt các phạm trù dẫn xuất ở trung tâm và trình bày các t-cấu trúc có chứng minh. [@weibel1994] trình bày trường hợp bị chặn và trường hợp không bị chặn cho các môđun trong chương cuối. [@kashiwaraschapira2006] làm việc với các phạm trù Grothendieck và chứng minh sự tồn tại của các giải thức K-nội xạ ở đó. [@verdier1996] vẫn là một nơi tốt để đọc cách dựng với đầy đủ chi tiết.
