---
title: "Ghi chú"
source: content/F11-homotopy-type-theory/05-n-types-hierarchy/notes.md
source_hash: "5e855dbc"
translator: agent
reviewed_by: ""
---

## Lịch sử

Voevodsky nhận ra rằng lý thuyết kiểu có thể định nghĩa các kiểu co rút được, các mệnh đề và các tập hợp, với mọi đường bậc cao được xét cùng một lúc. Ông cũng nhận ra rằng phép đệ quy bắt đầu từ tính co rút được định nghĩa toàn bộ chiếc thang các bậc [@hottbook2013, Chapter 3, Notes]. Ông đếm các bậc từ $0$. Ông bắt đầu thư viện Coq của mình vào tháng 2 năm 2010. Trong thư viện đó, mức h bằng $0$ có nghĩa là co rút được, mức h bằng $1$ có nghĩa là một mệnh đề và mức h bằng $2$ có nghĩa là một tập hợp. Vậy các số của ông là các số của chúng ta cộng thêm $2$ [@voevodsky2015]. F7 giữ cách đếm của ông. Cách đánh số từ $-2$ đến từ lý thuyết đồng luân, trong đó $n$-kiểu đồng luân là một khái niệm có từ lâu [@hottbook2013, Chapter 7, Notes].

Năm 1998, Hedberg chứng minh rằng trong một kiểu có đẳng thức quyết định được, các chứng minh của mỗi đẳng thức là duy nhất [@hedberg1998]. Cuốn sách HoTT chứng minh định lý này qua một quan hệ phản xạ kéo theo đẳng thức, tức là con đường của @thm:ntyp-relation-set [@hottbook2013, Section 7.2].

Escardó nhận xét rằng dạng của luật bài trung cho mọi kiểu mâu thuẫn với tính đơn trị. Chứng minh của @thm:ntyp-no-naive-negation nhờ phép đổi chỗ của $\mathbf{2}$ là của Coquand [@hottbook2013, Chapter 3, Notes]. Voevodsky đã đề xuất các quy tắc hạ bậc vũ trụ thuộc loại mà $\mathrm{PR}_i$ phát biểu, và cuốn sách HoTT liên hệ chúng với tiên đề khả quy (axiom of reducibility) của Russell và Whitehead [@hottbook2013, Chapter 3, Notes].

## Đi tiếp từ đây

Chương 7 dựng các phép chặt cụt, chúng đưa một kiểu tới một mệnh đề, một tập hợp hoặc một $n$-kiểu theo một cách phổ dụng. Khi đó “có một” có thể có nghĩa là một kiểu $\Sigma$ đã chặt cụt, và logic của các mệnh đề có thêm “hoặc” và “tồn tại” mà không kèm dữ liệu. Chương 7 cũng chỉ ra rằng tiên đề chọn cho mọi kiểu mâu thuẫn với tính đơn trị, như @sec:ntyp-logic đã làm với phủ định kép. Đường tròn của Chương 6 là kiểu đầu tiên vừa không phải là một tập hợp, vừa được dựng mà không cần vũ trụ nào, và Chương 8 chỉ ra rằng nó có bậc $1$.

@thm:ntyp-type-of-types cho một cận, và Kraus và Sattler đã chỉ ra rằng cận này là tốt nhất với mỗi $n \ge 0$, trong vũ trụ $\mathcal{U}_n$. Trong một bài báo năm 2015, họ chứng minh rằng vũ trụ $\mathcal{U}_n$ trong một tháp các vũ trụ đơn trị không phải là một $n$-kiểu. Họ cũng chứng minh rằng kiểu của các $n$-kiểu trong $\mathcal{U}_n$ là một $(n+1)$-kiểu nhưng không phải là một $n$-kiểu [@kraussattler2015]. Chứng minh của họ không cần các kiểu quy nạp bậc cao.

Tương đương $(X, u) = (Y, v) \simeq (X \simeq Y)$ của @thm:ntyp-type-of-types là trường hợp đơn giản nhất của nguyên lý đồng nhất cấu trúc ở Chương 11. Coquand và Danielsson đã chứng minh các dạng ban đầu của nguyên lý này cho các cấu trúc đại số trên các tập hợp, như các vị nhóm, và cho các tập sắp thứ tự bộ phận [@coquanddanielsson2013]. @ex:ntyp-groups là một ví dụ cùng loại.

## Sách khác

Cuốn sách HoTT trình bày các mệnh đề, các tập hợp và logic của chương này trong các Mục 3.1 đến 3.5, và trình bày các $n$-kiểu cùng với định lý Hedberg trong các Mục 7.1 và 7.2 [@hottbook2013]. Thứ tự ở đó ngược với thứ tự của chúng ta: cuốn sách phát biểu kết quả về phủ định kép trước khi chứng minh định lý Hedberg. Rijke [@rijke2025] trình bày chậm rãi hơn về các mệnh đề, các tập hợp và các bậc cao hơn, với nhiều bài tập.
