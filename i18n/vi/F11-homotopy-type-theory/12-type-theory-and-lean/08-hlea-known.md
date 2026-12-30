---
title: "Các hệ khác, và bản đồ của cuốn sách"
source: content/F11-homotopy-type-theory/12-type-theory-and-lean/08-hlea-known.md
source_hash: "51f1791d"
translator: agent
reviewed_by: ""
---

Lean 4 không thể nhận các định lý của cuốn sách này đúng như chúng được phát biểu. Các chương trình khác thì có thể, và một số người làm việc với các định lý như vậy bên trong Lean theo những cách khác. Mục này liệt kê chúng, rồi nhìn lại các tiên đề của cả cuốn sách. Ở đây ngày tháng là quan trọng: ta đã mở từng thư viện vào ngày 29 hoặc 30 tháng 12 năm 2026.

## Các chương trình kiểm tra lý thuyết kiểu này

Mỗi thư viện sau đây có một kiểu đồng nhất có thể có nhiều phần tử.

1. *Lean 2* có một chế độ thứ hai không có vũ trụ nào có tính không phân biệt chứng minh. Van Doorn, von Raumer và Buchholtz mô tả thư viện của nó, một thư viện được xây dựng cho lý thuyết đồng luân tổng hợp [@vandoornvonraumerbuchholtz2017]. Các kiểu quy nạp bậc cao nguyên thủy duy nhất của nó là các thương và các phép chặt cụt. Lean 2 không còn được phát triển nữa.
2. *Rocq*, chương trình trước đây có tên là Coq, có hai thư viện lớn. Thư viện HoTT chứa tính đơn trị, các kiểu quy nạp bậc cao và nhiều phần của lý thuyết đồng luân tổng hợp [@baueretal2017; @coqhott2026]. UniMath bắt đầu từ tính đơn trị và xây dựng toán học trên đó, chẳng hạn bổ sung đầy đủ Rezk của Chương 11 [@unimath2026].
3. *Agda* có thể được yêu cầu kiểm tra một tệp mà không có tiên đề K. Thư viện agda-unimath dùng điều này và giả định tính đơn trị như một tiên đề [@agdaunimath2026].
4. *Cubical Agda* thay đổi các quy tắc. Một đường là một hàm trên một đoạn, tính đơn trị là một định lý, và phép vận chuyển dọc theo $\mathrm{ua}(e)$ tính toán được [@vezzosimortbergabel2021]. Vậy không có tiên đề nào mà một chương trình có thể bị kẹt trên đó. Cuốn sách này đã dùng các quy tắc cũ hơn, trong đó $\mathrm{ua}$ là một hằng không có quy tắc tính toán.

## Công việc bên trong Lean

Một thư viện cho lý thuyết kiểu đồng luân trong Lean 3 hoặc Lean 4 phải tránh bước `Ident.ofEq` của @sec:hlea-sets. Thư viện hott3 cho Lean 3 và thư viện Ground Zero cho Lean 4 làm việc này theo cùng một cách [@hott3lean2020; @groundzero2026]. Chúng dùng một kiểu đồng nhất trong `Type`, và một chương trình xem xét từng chứng minh và từ chối nó nếu nó khử một mệnh đề vào dữ liệu. Ở đó tính đơn trị là một tiên đề. Với mọi quy tắc của Lean, tiên đề này sai, theo @prop:hlea-own-identity. Vậy mọi sự tin cậy đều dựa vào phép kiểm tra đó. Các tác giả của hott3 gọi tính phi mâu thuẫn của nó là một giả thuyết.

Cách kia coi lý thuyết kiểu như một đối tượng nghiên cứu. HoTTLean định nghĩa cú pháp của một lý thuyết kiểu có các kiểu Π, các kiểu Σ và các kiểu đồng nhất trong Lean 4, và nó diễn giải cú pháp này trong các grupoit [@hottlean2026]. Vào ngày 30 tháng 12 năm 2026, nó chưa có kiểu quy nạp bậc cao nào, và các tác giả của nó gọi nó là công việc đang tiến hành. Ở đây không có gì xung đột với tính không phân biệt chứng minh, vì kiểu đồng nhất là một phần của cú pháp và một tập các mũi tên, chứ không phải `Eq` của Lean.

## Một bản đồ của cuốn sách

Mỗi định lý của cuốn sách này giả định bao nhiêu? @fig:hlea-volume xếp các kết quả chính theo các tiên đề mà chứng minh của chúng dùng. Mỗi chứng minh dùng các quy tắc cho các kiểu xuất hiện trong phát biểu của nó, và từ Chương 6 trở đi các quy tắc cho các kiểu quy nạp bậc cao nằm trong số đó.

::: figure fig:hlea-volume {fig=f11-hlea-volume width=0.98}
Các kết quả chính của Chương 1 đến 11, được sắp xếp theo các tiên đề mà chứng minh của chúng dùng. Cột thứ nhất cần các quy tắc của lý thuyết kiểu và không cần tiên đề nào. Cột thứ hai cần tính ngoại diên của hàm. Cột thứ ba cần tính đơn trị cho một hoặc hai vũ trụ, và hầu hết các chứng minh của nó cũng dùng tính ngoại diên của hàm.
:::

Đây là các định lý đứng sau các tên, từ cột bên trái tới cột bên phải.

- *Không tiên đề.* Đó là @thm:mltt-based-induction, @thm:mltt-choice-map, @thm:pths-sigma-paths, @thm:pths-eckmann-hilton, @thm:eqvt-contractible-fibres, @thm:eqvt-fundamental-identity, @thm:ntyp-hedberg và @thm:hits-circle-suspension. Nguyên lý của @thm:sipr-principle cũng thuộc về đây: nó giả định rằng một phạm trù là đơn trị, và nó không dùng tiên đề nào.
- *Tính ngoại diên của hàm.* Đó là @thm:uafe-equivalence-property, @thm:ntyp-closure trong các phần về kiểu Π, @thm:hits-circle-universal, @thm:hits-pushout-universal và @thm:trnc-join-connectivity.
- *Tính đơn trị.* Đó là @thm:uafe-funext, @prop:uafe-universe-not-set, @thm:ntyp-type-of-types, @prop:hits-loop-nontrivial, @thm:hits-flattening, @thm:trnc-image-factorization, @thm:trnc-quotient-effective, @thm:scir-loops, @thm:scir-bouquet, @thm:hfib-coverings, @thm:hfib-long-exact, @thm:hfib-hopf, @thm:freu-freudenthal, @thm:freu-spheres và @cor:sipr-groups.

Quy luật này có một lý do. Hãy đọc các quy tắc của cuốn sách này trong Lean, với `Ident` là kiểu đồng nhất. Khi đó mọi kiểu là một tập hợp. Các quy tắc của Chương 1 và 2 đúng, với một ngoại lệ mà ta nêu tên dưới đây. Tính ngoại diên của hàm cũng đúng, và các quy tắc của Chương 6 và 7 đúng ở một dạng thu gọn.

- *Đường tròn.* Hãy đọc nó là `Unit`, với `base := ()` và `loop := refl`. Với một họ $P$ trên `Unit` và $b : P(\mathrm{base})$, hàm có giá trị $b$ cho phép quy nạp trên đường tròn. Quy tắc của nó cho $\mathrm{loop}$ đòi hỏi một đường giữa hai phần tử của một kiểu `Ident x y`, nên nó đúng theo @prop:hlea-own-identity và `Ident.ofEq`.
- *Các đối tích thớ.* Hãy đọc chúng là các thương của @exr:hlea-set-pushout. Nguyên lý quy nạp là nguyên lý của thương, `Quot.rec`. Nó đòi hỏi điều kiện trên $\mathrm{glue}$ dưới dạng một đẳng thức `Eq` dọc theo `Quot.sound`, cho mỗi cặp có quan hệ với nhau. Các đường đã cho sinh ra các đẳng thức này nhờ `Ident.toEq`, vì phép vận chuyển dọc theo `Ident.ofEq h` trùng với phép vận chuyển dọc theo `h`. Trên một lớp `Quot.mk` nó tính theo định nghĩa, nên các quy tắc cho $\mathrm{inl}$ và $\mathrm{inr}$ vẫn là các phán đoán. Quy tắc cho $\mathrm{glue}$ đúng như đối với đường tròn. Các phép treo, các phép nối và các bộ đối cân bằng là các đối tích thớ.
- *Các phép chặt cụt.* Với $n \ge 0$, hãy đọc $\lVert A \rVert_n$ là $A$, vốn là một tập hợp và do đó là một $n$-kiểu. Hãy đọc $\lVert A \rVert_{-1}$ là thương của $A$ theo quan hệ luôn đúng. Hai phần tử bất kỳ của nó bằng nhau, theo `Quot.ind` và `Quot.sound`, nên nó là một mệnh đề. Ở đây `Quot.rec` đòi hỏi rằng một số phần tử nhất định của một kiểu $P(z)$ bằng nhau. Chúng bằng nhau, vì quy tắc này áp dụng cho các họ các mệnh đề.

Ngoại lệ liên quan tới các vũ trụ. Trong cuốn sách này chúng là tích lũy: một kiểu của $\mathcal{U}_0$ cũng là một kiểu của $\mathcal{U}_1$ (@sec:mltt-universes). Trong Lean, một kiểu `A : Type` không là một kiểu của `Type 1`, và `ULift A` là một kiểu mới. Vì vậy một chứng minh dùng tính tích lũy, như Chương 5 làm cho luật bài trung, không nhất thiết là một chứng minh trong Lean đúng như nó được viết. Về những chứng minh như vậy, cách đọc này không nói gì.

Bây giờ hãy lấy một chứng minh chỉ dùng tính ngoại diên của hàm và các quy tắc của Chương 1, 2, 6 và 7, mà không dùng tính tích lũy. Khi được đọc trong Lean, nó là một chứng minh ở đó. Vì vậy nó không thể chỉ ra rằng một vòng nào đó khác $\mathrm{refl}$, theo @prop:hlea-own-identity, trừ khi bản thân Lean có một mâu thuẫn.

Trong cuốn sách này, mỗi định lý tìm ra một vòng như vậy đều dùng tính đơn trị. Họ mã của đường tròn trong Chương 8 là một họ kiểu xoay theo $\mathrm{succ}$, và tính đơn trị biến phép xoay đó thành một đường. Họ này cho $\pi_1(S^1) \cong \mathbb{Z}$. Từ nhóm này, phân thớ Hopf cho $\pi_2(S^2) \cong \mathbb{Z}$, và sau đó định lý Freudenthal cho các nhóm $\pi_n(S^n)$ với $n \ge 3$.

## Những gì bạn chứng minh được bây giờ, và những gì còn mở

Bạn có thể tính $\pi_1$ của đường tròn và của một bó đường tròn, $\pi_3(S^2)$ và $\pi_n(S^n)$, và mỗi bước đều quay về các quy tắc mà bạn biết. Bạn có thể chứng minh rằng các kiểu tương đương có chung mọi tính chất, và rằng các nhóm đẳng cấu thì bằng nhau. Bạn cũng có thể nói một chứng minh như vậy giả định gì, và vì sao Lean không chấp nhận nó đúng như nó được viết.

Một định lý như vậy nói gì về các không gian của tôpô? Mô hình đơn hình biến một chứng minh có một vũ trụ đơn trị thành một định lý về các phức Kan [@kapulkin2021]. Các kiểu của Chương 6 và nhiều vũ trụ hơn đòi hỏi thêm công việc, chẳng hạn [@lumsdaineshulman2020]. Tất cả những điều này nói về một loại mô hình. Một giả thuyết mạnh hơn nhiều nói rằng lý thuyết kiểu này là ngôn ngữ nội tại của mọi $\infty$-topos sơ cấp. Đó là các phạm trù bậc cao hoạt động giống như phạm trù của các không gian. Tính tới tháng 12 năm 2026, có ba bản thảo tuyên bố một chứng minh, và một trong số đó báo cáo một bản hình thức hóa trong Lean. Không bản thảo nào đã được bình duyệt [@maruyama2026; @petrowitsch2026; @maruyamaseya2026].

Câu hỏi thứ hai gần với cuốn sách này hơn. Ta đã chứng minh ở @thm:scir-bouquet rằng bó đường tròn trên một tập hợp có đẳng thức quyết định được là một $1$-kiểu. Với một tập hợp tổng quát, câu hỏi này vẫn để mở trong các tài liệu cho tới bản thảo được nêu tên trong @sec:scir-classical. Bản thảo đó chưa được bình duyệt. Và các nhóm $\pi_k(S^n)$ ở trên miền ổn định không theo một quy luật đơn giản nào đã biết, trong lý thuyết kiểu cũng như trong tôpô. @fig:freu-table cho thấy các nhóm đầu tiên trong số đó.

::: check chk:hlea-known

1. Vì sao một thư viện có kiểu đồng nhất trong `Type` vẫn phải kiểm tra các chứng minh của nó trong Lean 4?
2. Cột nào của @fig:hlea-volume chứa định lý rằng $S^1$ là phép treo của $\mathbf{2}$, và cột nào chứa định lý rằng $\mathrm{loop}$ không phải là $\mathrm{refl}$?
3. Một định lý trong cột thứ nhất có đúng trong Lean không, khi các kiểu của nó được đọc như trong @sec:hlea-sets? Hãy thử điều này với định lý Hedberg.
:::
