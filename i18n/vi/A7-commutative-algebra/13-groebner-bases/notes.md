---
title: "Ghi chú"
source: content/A7-commutative-algebra/13-groebner-bases/notes.md
source_hash: "651a1928"
translator: agent
reviewed_by: ""
---

## Lịch sử

Mùa xuân năm 1964, Wolfgang Gröbner trình bày một thủ tục cho các iđêan có chiều bằng 0 trong một lớp học ở Innsbruck. Thủ tục này tìm một cơ sở của $k[x_1, \dots, x_n]/I$ bằng cách lần lượt so sánh các tích của các đơn thức. Khi nào có thể dừng là một câu hỏi còn mở. Luận án của học trò ông, Bruno Buchberger, nghiên cứu câu hỏi này [@buchberger1965]. Luận án chứng minh rằng các cặp phần tử sinh là đủ, và cho các quy tắc để bỏ qua một số cặp. Bài báo năm 1970 của ông xử lý mọi iđêan và đặt tên cho S-đa thức. Bài báo chứng minh rằng thuật toán dừng, và dùng kết quả này để quyết định các phương trình có nghiệm hay không [@buchberger1970]. Các cơ sở này mang tên Gröbner.

Có hai ý tưởng ra đời sớm hơn hoặc độc lập. Macaulay được ghi nhận là người so sánh các hàm Hilbert của một iđêan và của các đơn thức cao nhất của nó, trong công trình của ông về các hệ môđula [@macaulay1927]. Hironaka được ghi nhận với thuật ngữ cơ sở chuẩn [@hironaka1964]. Ông muốn nói đến các phần tử mà các dạng khởi đầu của chúng sinh ra iđêan của mọi dạng khởi đầu, như trong Chương 8. Ở đó ta so sánh các bậc thấp nhất, không phải các bậc cao nhất. Chặn dưới cho chi phí được ghi nhận cho Mayr và Meyer [@mayrmeyer1982], và Hermann đã có chặn trên vào năm 1926 [@hermann1926].

## Đi tiếp từ đây

Chương này giữ ba lời hứa. Chứng minh của @prop:noeth-leading-terms trong A4 nay là một thuật toán. Các chứng chỉ và các căn của Chương 6 không cần chặn nào cho việc tìm kiếm. Các giao và các thương của Chương 4 có thể tính được cho cả những iđêan không phải là iđêan đơn thức. Các dạng nhanh hơn của thuật toán có trong [@coxlittleoshea2015, Chapter 10]. G7 nghiên cứu ảnh của các ánh xạ giữa các đa tạp, và phép khử tính bao đóng của chúng, như ở cuối @sec:grob-elimination.

Trong Mathlib [@mathlib2026], một thứ tự đơn thức là một phần tử của kiểu `MonomialOrder`. Nó được cho bởi một thứ tự tuyến tính trên các số mũ, với phần tử nhỏ nhất $0$. Hai thứ tự `MonomialOrder.lex` và `MonomialOrder.degLex` là lex và grlex. Cấu trúc này có thứ tự tốt của @prop:grob-well-ordered như một phần dữ liệu của nó, trong thành phần `MonomialOrder.wellFoundedLT_syn`. Số mũ của $\mathrm{LM}(f)$ là `MonomialOrder.degree`, còn `MonomialOrder.leadingCoeff` và `MonomialOrder.leadingTerm` cho $\mathrm{LC}(f)$ và $\mathrm{LT}(f)$. Số mũ của tích hai đa thức khác không là tổng của hai số mũ, theo `MonomialOrder.degree_mul`. Một bước của phép chia là `MonomialOrder.reduce`, và đơn thức cao nhất giảm theo `MonomialOrder.degree_reduce_lt`. Tệp `Mathlib/RingTheory/MvPolynomial/Groebner.lean` chứa thuật toán chia, mặc dù mang tên như vậy. Ở đó @thm:grob-division là `MonomialOrder.div`, và `MonomialOrder.div_set` chia cho một tập. Đa thức `MonomialOrder.sPolynomial` là $\mathrm{LC}(f)\,\mathrm{LC}(g)\,S(f, g)$ theo ký hiệu dùng ở đây. Phần 1 của @lem:grob-cancellation có dạng `MonomialOrder.sPolynomial_decomposition`. Trong phiên bản mà ta đã tìm, ta không thấy grevlex, không thấy cơ sở Gröbner và không thấy dạng nào của @thm:grob-criterion.

## Sách khác

[@coxlittleoshea2015] là sách nhập môn tiêu chuẩn, với Chương 2 về cơ sở Gröbner, Chương 3 về phép khử và Chương 10 về các thuật toán nhanh hơn. [@eisenbud1995, Chapter 15] là một chương về cơ sở Gröbner trong một giáo trình viết với cái nhìn hướng tới hình học. [@dummitfoote2004, Section 9.6] trình bày cơ sở Gröbner trong một mục.
