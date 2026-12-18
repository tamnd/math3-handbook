---
title: Ghi chú
source: content/F6-category-theory/01-categories/notes.md
source_hash: "34fd3c4d"
translator: agent
reviewed_by: ""
---

## Lịch sử

Samuel Eilenberg và Saunders Mac Lane định nghĩa phạm trù, hàm tử và phép biến đổi tự nhiên vào năm 1945 [@eilenbergmaclane1945]. Mục đích của họ là chữ “tự nhiên”: họ muốn giải thích vì sao đẳng cấu giữa một không gian hữu hạn chiều và không gian song đối ngẫu của nó là tự nhiên, còn đẳng cấu giữa nó và không gian đối ngẫu thì không. Cần có hàm tử để phát biểu điều này, và cần có phạm trù để làm nguồn và đích của hàm tử. Về sau họ nói rằng phạm trù được định nghĩa để định nghĩa hàm tử, còn hàm tử được định nghĩa để định nghĩa phép biến đổi tự nhiên. Bài báo của họ đã có phạm trù các nhóm, phạm trù các không gian, phạm trù đối, tích của hai phạm trù và tính đối ngẫu của các mũi tên, và đã nêu ra vấn đề kích thước mà @sec:cat-size bàn đến.

Năm 1950, Mac Lane nhận thấy rằng phần lớn lý thuyết nhóm có thể phát biểu chỉ bằng mũi tên [@maclane1950]. Ông viết tích trực tiếp và tích tự do của các nhóm thành hai khái niệm đối ngẫu, và tìm các tiên đề mà một phạm trù các nhóm thỏa mãn. Trong các sách đại số cũ, các từ “đơn cấu” và “toàn cấu” có nghĩa là một đồng cấu đơn ánh và một đồng cấu toàn ánh. Nghĩa theo tính giản ước của @def:cat-mono-epi ra đời cùng với việc nghiên cứu phạm trù, và hai nghĩa tách khỏi nhau khi các ví dụ như @thm:cat-epi-ring xuất hiện.

Câu hỏi liệu mọi toàn cấu của nhóm có là toàn ánh hay không đã bỏ ngỏ trong vài năm. Người ta đã biết một chứng minh dùng tích tự do hợp nhất, và năm 1970 C. E. Linderholm đưa ra chứng minh ngắn bằng các hoán vị của lớp kề mà @thm:cat-epi-grp dùng [@linderholm1970]. Cùng năm đó, Peter Freyd chứng minh rằng phạm trù đồng luân của các không gian có điểm gốc không có hàm tử trung thành nào đến phạm trù các tập [@freyd1970]. Vậy một phạm trù có thể lớn và tự nhiên mà các mũi tên của nó không phải là ánh xạ giữa các tập. @exr:cat-freyd-outline đọc lướt lập luận của ông.

Grothendieck đưa vào khái niệm vũ trụ đầu những năm 1960, cho các phạm trù lớn gồm các bó của hình học đại số. Vũ trụ giải quyết vấn đề kích thước của @sec:cat-size, với cái giá là các bản số không đạt tới được.

## Đi tiếp từ đây

Chương 2 định nghĩa hàm tử, tức là các mũi tên giữa các phạm trù, và phép biến đổi tự nhiên, tức là các mũi tên giữa các hàm tử. Các hàm tử quên từ $\mathsf{Grp}$ và $\mathsf{Top}$ đến $\mathsf{Set}$ giải thích nhận xét trong @sec:cat-opening rằng nhóm tự do có hai loại mũi tên. Chương 3 hỏi khi nào hai phạm trù có cùng hình dạng, và chứng minh rằng $\mathrm{Mat}_K$ và phạm trù các không gian vectơ hữu hạn chiều có cùng hình dạng. Chương 4 chứng minh bổ đề Yoneda và gộp bốn tam giác của @fig:cat-opening thành một phát biểu, đó là một biểu diễn của một hàm tử. Chương 5 định nghĩa giới hạn như giới hạn trên các phạm trù nhỏ của @sec:cat-small, và Chương 6 định nghĩa phép liên hợp. Đơn cấu và toàn cấu trở lại ở Chương 9, nơi một phạm trù abel là một phạm trù trong đó mọi đơn cấu là một hạt nhân và mọi toàn cấu là một đối hạt nhân.

Gói `fincat` được dùng trong các chương trình của các chương sau; các chương trình này thêm hàm tử, phép biến đổi tự nhiên và giới hạn của các phạm trù hữu hạn. Trong Mathlib [@mathlib2026], một cấu trúc phạm trù trên một kiểu `C` là `CategoryTheory.Category C`, với hợp thành viết là `f ≫ g` theo thứ tự của biểu đồ, và các luật `Category.assoc` và `Category.id_comp`. Một đẳng cấu là một cấu trúc `CategoryTheory.Iso`, còn tính chất là đẳng cấu là `CategoryTheory.IsIso`. Đơn cấu và toàn cấu là các lớp kiểu `CategoryTheory.Mono` và `CategoryTheory.Epi`, còn đơn cấu chẻ và toàn cấu chẻ là `CategoryTheory.SplitMono` và `CategoryTheory.SplitEpi`. Phạm trù đối là `Cᵒᵖ`, phạm trù tích là `CategoryTheory.prod`, phạm trù lát cắt là `CategoryTheory.Over X`, một grupoit là `CategoryTheory.Groupoid`, và một phạm trù con đầy là `CategoryTheory.ObjectProperty.FullSubcategory`.

## Sách khác

[@maclane1998, Chapter I] là nguồn kinh điển cho chương này. Sách viết ngắn gọn, giả định người đọc đã biết nhóm, vành và không gian, và có nhiều ví dụ. [@riehl2016, Chapter 1] trình bày cùng nội dung với nhiều ví dụ từ tôpô hơn, và bàn kỹ về kích thước. [@leinster2014, Chapter 1] viết cho người đọc lần đầu gặp phạm trù, và có một bộ bài tập tốt. Cả ba cuốn đều chứa các sự kiện về toàn cấu của vành và của nhóm mà các bài tập của chương này cần đến.
