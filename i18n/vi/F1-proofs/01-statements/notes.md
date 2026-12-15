---
title: Ghi chú
source: content/F1-proofs/01-statements/notes.md
source_hash: "5f4bd6d3"
translator: agent
reviewed_by: ""
---

## Lịch sử

Logic như một phép tính với các ký hiệu bắt đầu từ thế kỷ mười chín. Năm 1847, Augustus De Morgan xuất bản một cuốn sách về logic hình thức, trong đó nêu các quy tắc phủ định những thuật ngữ ghép, các quy tắc nay mang tên ông [@demorgan1847]. Năm 1854, George Boole viết logic thành một đại số [@boole1854]. Các ký hiệu của ông đại diện cho các lớp sự vật, với $xy$ là các sự vật thuộc cả $x$ lẫn $y$, 1 là mọi thứ và 0 là không có gì. Các luật ở @prop:stmt-laws là các luật của đại số của ông, và tên “Boolean” cho các giá trị đúng và sai trong lập trình đến từ tên ông.

Năm 1879, Gottlob Frege đưa ra ngôn ngữ hình thức đầu tiên có thể viết mọi mệnh đề của toán học [@frege1879]. Ngôn ngữ đó có ký hiệu cho “không”, “nếu ... thì” và “với mọi”, cùng các quy tắc nói rằng một chứng minh được đi những bước nào. Cách viết của ông là hai chiều và khó in, và ngày nay không ai dùng nó, nhưng ý tưởng của ông về một chứng minh như một danh sách công thức, mỗi công thức được kiểm tra bằng một quy tắc, là ý tưởng đứng sau Lean.

Bảng chân trị như một phương pháp ra đời muộn hơn. Emil Post dùng các bảng giá trị chân lý năm 1921 [@post1921], và ông chứng minh rằng các công thức đúng ở mọi hàng chính là các công thức mà một hệ tiên đề nhất định chứng minh được. Ludwig Wittgenstein dùng cùng các bảng đó năm 1922, và ông đặt tên hằng đúng và hằng sai cho hai trường hợp cực biên [@wittgenstein1922, 4.46]. Năm 1913, Henry Sheffer chỉ ra rằng một phép nối là đủ để dựng mọi phép nối khác [@sheffer1913]. @exr:stmt-nand yêu cầu bạn chứng minh điều này.

Năm 1938, trong một bài báo rút ra từ luận văn thạc sĩ của mình, Claude Shannon chỉ ra rằng các mạch công tắc tính các công thức logic: công tắc mắc nối tiếp cho “và”, còn công tắc mắc song song cho “hoặc” [@shannon1938]. Đó là ý tưởng của @fig:stmt-switches, và đó là lý do mỗi con chip máy tính là một công thức logic lớn bằng silic.

Câu đố bốn tấm thẻ ở phần mở đầu là của Peter Wason [@wason1968]. Năm 1982, Richard Griggs và James Cox nhận thấy phần lớn mọi người giải được câu đố khi quy tắc nói về tuổi được uống rượu bia, như ở câu hỏi thứ tư của @chk:stmt-tautologies [@griggs1982]. Phần logic vẫn như cũ.

## Đi tiếp từ đây

Chương 2 thêm các cụm “với mọi” và “tồn tại”, những điều mà các công thức của chương này không diễn đạt được. Chương 3 dùng các tương đương ở @sec:equivalence làm phương pháp chứng minh. Mệnh đề phản đảo trở thành phép chứng minh bằng phản đảo, @prop:stmt-iff-two-implications trở thành phép chứng minh một mệnh đề “khi và chỉ khi” theo hai chiều, và luật bài trung trở thành phép chứng minh bằng cách xét các trường hợp. Chương 4 về tập hợp lại dùng các luật logic dưới dạng các luật cho phép hợp và phép giao, và các biểu đồ Venn ở @fig:stmt-venn-connectives là hình vẽ cho cả hai. Một giáo trình logic chứng minh rằng mỗi hằng đúng đều suy ra được từ một danh sách ngắn các tiên đề bằng modus ponens. Đó là định lý đầy đủ cho mệnh đề, mà Post là người đầu tiên chứng minh.

## Sách khác

[@velleman2019, Chapter 1] trình bày cùng các phép nối với nhiều bài tập về việc dịch các câu tiếng Anh. [@hammack2018, Chapter 2] là một giáo trình miễn phí với một chương ngắn và sáng sủa về logic. [@macbeth2023] dạy chứng minh bằng Lean ngay từ trang đầu, và cuốn sách trình bày các chứng minh của chương này theo cách viết ở @sec:lean. Các cuốn sách câu đố của Smullyan, bắt đầu từ [@smullyan1978], rèn luyện việc dùng bảng chân trị với những hiệp sĩ luôn nói thật và những kẻ bịp luôn nói dối.
