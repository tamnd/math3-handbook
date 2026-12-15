---
title: Tóm tắt
source: content/F2-logic/04-propositional-completeness/summary.md
source_hash: "790f43e7"
translator: agent
reviewed_by: ""
---

- Tính đúng đắn: nếu $\Gamma \vdash \varphi$ thì $\Gamma \models \varphi$ (@thm:psc-soundness). Chứng minh là một phép quy nạp trên phép suy dẫn với một khẳng định về các giả thiết mở. Một phản mô hình, tức một phép gán thỏa $\Gamma$ nhưng không thỏa $\varphi$, chứng minh $\Gamma \nvdash \varphi$, và @alg:psc-countermodel tìm một phản mô hình bằng DPLL.
- Một bảng ba giá trị, với $a \to b = 1$ khi $a \leq b$, giữ giá trị $1$ qua mỗi quy tắc trừ RAA. Vậy $p \vee \neg p$, $\neg \neg p \to p$ và luật Peirce không suy dẫn được trong logic trực giác (@prop:psc-peirce-not-intuitionistic).
- $\Gamma$ phi mâu thuẫn khi $\Gamma \nvdash \bot$ (@def:psc-consistent). $\Gamma \nvdash \varphi$ khi và chỉ khi $\Gamma \cup \{\neg \varphi\}$ phi mâu thuẫn, và một tập phi mâu thuẫn khi mỗi tập con hữu hạn của nó phi mâu thuẫn (@prop:psc-consistent-iff). Tính đầy đủ tương đương với: mỗi tập phi mâu thuẫn đều thỏa được (@prop:psc-completeness-form).
- Một tập phi mâu thuẫn tối đại chứa $\varphi$ hoặc $\neg \varphi$ với mỗi $\varphi$, và nó tuân theo các bảng chân trị của $\neg$, $\wedge$, $\vee$ và $\to$ (@prop:psc-maximal-properties). Bổ đề Lindenbaum mở rộng mỗi tập phi mâu thuẫn thành một tập phi mâu thuẫn tối đại, qua một danh sách mọi công thức (@thm:psc-lindenbaum).
- Phép gán $v(p) = 1$ với $p \in \Gamma^*$ làm đúng chính xác các công thức của $\Gamma^*$ (@lem:psc-truth-lemma). Vậy mỗi tập phi mâu thuẫn đều thỏa được, và $\Gamma \models \varphi$ kéo theo $\Gamma \vdash \varphi$ (@thm:psc-completeness, @cor:psc-strong-completeness).
- Với một $\Gamma$ hữu hạn, một bảng chân trị quyết định liệu $\Gamma \vdash \varphi$ hay không (@cor:psc-decidable).
- Tính compact: một tập công thức thỏa được khi mỗi tập con hữu hạn của nó thỏa được (@thm:psc-compactness). Nó suy ra từ tính đầy đủ và tính hữu hạn của các phép suy dẫn. Một bài toán có vô hạn điều kiện, như việc mở rộng một thứ tự, trở thành một tập công thức có các phần hữu hạn giải được.
- Bổ đề König: một cây xâu nhị phân vô hạn có một đường đi vô hạn (@thm:psc-konig). Cây các phép gán bộ phận cho một chứng minh thứ hai của tính compact (@thm:psc-compactness-konig). Với nó, một bản đồ vô hạn có một phép tô bốn màu, và một tập viên gạch lát được mặt phẳng khi nó lát được mỗi hình vuông hữu hạn (@prop:psc-tiling).
- Với bổ đề Zorn, bổ đề Lindenbaum và tính đầy đủ đúng cho một tập biến bất kỳ (@sec:psc-zorn).
