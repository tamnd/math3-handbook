---
title: Ghi chú
source: content/N3-real-analysis/09-baire/notes.md
source_hash: "6dc0536e"
translator: agent
reviewed_by: ""
---

## Lịch sử

Karl Weierstrass trình bày hàm liên tục không có đạo hàm của ông trước Viện Hàn lâm Berlin ngày 18 tháng 7 năm 1872. Ông không tự công bố nó. Paul du Bois-Reymond in hàm và chứng minh vào năm 1875, trong một bài báo phân loại các hàm theo dáng điệu của chúng trên các khoảng nhỏ [@duboisreymond1875]. Chứng minh của @prop:baire-weierstrass-function là chứng minh của Weierstrass, với điều kiện $ab > 1 + \tfrac{3\pi}{2}$ của ông cho một số nguyên lẻ $b$. Teiji Takagi đưa ra ví dụ đơn giản hơn bằng các sóng răng cưa trong một ghi chú dài hai trang năm 1903 [@takagi1903]. Pieter Allaart và Kiko Kawamura tổng quan các công trình sau này về hàm đó [@allaart2012]. Godfrey Harold Hardy bỏ được điều kiện phụ vào năm 1916. Ông chứng minh rằng $W$ không có đạo hàm hữu hạn mỗi khi $ab \ge 1$, và rằng nó thỏa mãn cận của @exr:baire-holder [@hardy1916].

Định lý của chương có hai nguồn gốc. Năm 1897, William Fogg Osgood chứng minh rằng một dãy hàm liên tục hội tụ tại mỗi điểm của một khoảng thì bị chặn trên một khoảng con nào đó. Chứng minh của ông dùng một dạng của định lý cho đường thẳng thực [@osgood1897]. René Baire chứng minh định lý trong $\mathbb{R}^n$ trong luận án năm 1899 của ông. Ông đặt tên cho các tập thuộc phạm trù thứ nhất và thứ hai, nghiên cứu các giới hạn của các hàm liên tục, và chứng minh @thm:baire-class-one cùng chiều ngược lại của @exr:baire-class-one-closed [@baire1899]. Năm 1881, khi còn là sinh viên ở Pisa, Vito Volterra đã chỉ ra rằng không hàm nào trên đường thẳng liên tục đúng tại các số hữu tỉ (@cor:baire-no-rational-continuity) [@oconnor2013v].

Trường phái Ba Lan đưa định lý vào các không gian hàm. Stefan Banach và Hugo Steinhaus chứng minh nguyên lý bị chặn đều năm 1927, trong một bài báo về sự ngưng tụ các điểm kỳ dị ở phần 2 của @thm:baire-uniform-boundedness [@banachsteinhaus1927]. Năm 1931, Banach và Stefan Mazurkiewicz chứng minh, trong hai bài báo của cùng một tập san, rằng các hàm có đạo hàm tại một điểm nào đó tạo thành một tập gầy của $C[0, 1]$ [@banach1931; @mazurkiewicz1931]. Cuốn sách của John Oxtoby so sánh các tập gầy theo phạm trù với các tập có độ đo không, và chỉ ra hai khái niệm tập nhỏ này trùng nhau tới mức nào [@oxtoby1980].

## Đi tiếp từ đây

Chương 10 chứng minh rằng một họ đồng liên tục trên một không gian compact bị chặn tại mỗi điểm thì bị chặn đều. Ở đó tính đồng liên tục thay thế định lý Baire trong kết quả của Osgood. Chương 13 định nghĩa các tập có độ đo không, một khái niệm thứ hai về tập nhỏ. Hai khái niệm này khác nhau: $\mathbb{R}$ là hợp của một tập gầy và một tập có độ đo không [@oxtoby1980]. N7, Chương 5 dùng định lý Baire cho định lý ánh xạ mở và định lý đồ thị đóng, và chứng minh đầy đủ nguyên lý bị chặn đều cho các họ toán tử. G1 nghiên cứu các không gian Baire trong tôpô đại cương. Cuốn sách về giải tích Fourier của kệ N nghiên cứu sự hội tụ của chuỗi Fourier, và dựng các hàm liên tục có chuỗi Fourier phân kỳ.

## Sách khác

[@rudin1976, Chapter 7] đưa ra một hàm liên tục không đâu khả vi dựng từ các sóng răng cưa, gần với hàm Takagi, và [@rudin1976, Chapter 3] phát biểu định lý Baire như một bài tập. [@pugh2015, Chapter 4] chứng minh định lý Baire và dùng nó để chỉ ra rằng hàm liên tục điển hình là không đâu khả vi. [@tao2016b] đưa ra một hàm kiểu Weierstrass trong các bài tập về hội tụ đều. [@searcoid2006] chứng minh định lý Baire cho các không gian mêtric đầy đủ, cùng các ứng dụng của nó. [@oxtoby1980] trình bày phạm trù và độ đo song song với nhau, và [@kechris1995] đặt định lý vào lý thuyết tập mô tả, với các lớp Baire ở mọi cấp. Mathlib gọi một không gian Baire là `BaireSpace`, và một không gian mêtric đầy đủ là một không gian Baire nhờ instance `BaireSpace.of_completelyPseudoMetrizable`. Định lý Baire là `dense_iInter_of_isOpen` và `dense_iInter_of_isOpen_nat`, và phần 3 của @cor:baire-category là `dense_iUnion_interior_of_closed` và `nonempty_interior_of_iUnion_of_closed`. Các tập không đâu trù mật, các tập gầy và các tập $G_\delta$ là `IsNowhereDense`, `IsMeagre` và `IsGδ`. Các tập phần dư tạo thành bộ lọc `residual`, và `dense_of_mem_residual` là phần 1 của @cor:baire-category. Các tập của @thm:baire-continuity-points và @ex:baire-g-delta là `IsGδ.setOfPred_continuousAt` và `IsGδ.setOfPred_irrational`. Nguyên lý bị chặn đều là `banach_steinhaus` [@mathlib2026].
