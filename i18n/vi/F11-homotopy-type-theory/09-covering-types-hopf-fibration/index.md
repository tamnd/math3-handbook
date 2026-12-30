---
title: "Không gian phủ và phân thớ Hopf"
source: content/F11-homotopy-type-theory/09-covering-types-hopf-fibration/index.md
source_hash: "a0e0b868"
translator: agent
reviewed_by: ""
---

Một họ kiểu trên một kiểu $B$ là một không gian nằm trên $B$: mỗi điểm của $B$ có một thớ, và mỗi đường của $B$ di chuyển các thớ. Chương này nghiên cứu các họ như thế theo hai cách. Khi các thớ là tập hợp, các họ chính là các phủ, và ta phân loại chúng bằng các tác động của nhóm cơ bản. Khi các thớ không phải là tập hợp, dãy khớp dài nối các nhóm đồng luân của thớ, của không gian toàn phần và của đáy. Sau đó ta dựng một họ đường tròn trên mặt cầu $2$ chiều mà không gian toàn phần là mặt cầu $3$ chiều, và từ đó tính $\pi_2(S^2) \cong \mathbb{Z}$. @fig:hfib-rings vẽ các đường tròn của họ này thành các vòng tròn móc vào nhau.

::: figure fig:hfib-rings {fig=f11-hfib-rings width=0.8}
Các thớ của phân thớ Hopf, vẽ trong không gian bằng phép chiếu nổi. Mỗi vòng tròn là thớ trên một điểm của một đường vĩ tuyến trên $S^2$. Hai vòng tròn bất kỳ móc vào nhau một lần, và các vòng tròn của cùng một vĩ tuyến lấp đầy một mặt xuyến.
:::

## Mục tiêu

Học xong chương này, bạn có thể:

- phân loại các phủ của một kiểu $0$-liên thông có điểm gốc bằng các tập hợp có tác động của nhóm cơ bản của kiểu đó, và đếm các phủ nhỏ;
- viết ra dãy thớ của một ánh xạ bảo toàn điểm gốc, và chứng minh rằng các nhóm đồng luân của nó tạo thành một dãy khớp dài;
- dùng tính khớp và tính liên thông để tính các nhóm đồng luân;
- định nghĩa H-không gian, và chỉ ra rằng đường tròn là một H-không gian;
- làm phép dựng Hopf trên một H-không gian, và chứng minh rằng không gian toàn phần của nó là một phép nối;
- tính $\pi_2(S^2) \cong \mathbb{Z}$ bằng phân thớ Hopf, và so sánh nó với ánh xạ cổ điển của Hopf.

## Kiến thức cần có

Bạn cần Chương 2: các không gian vòng (@def:pths-loops), phép vận chuyển (@thm:pths-transport-paths) và các đường trong một kiểu $\Sigma$ (@thm:pths-sigma-paths). Bạn cần Chương 3: [[homotopy-fibre-of-map|thớ đồng luân của một ánh xạ]] và các thớ của một phép chiếu (@prop:eqvt-fibre-projection). Bạn cần Chương 4: [[univalence-axiom|tiên đề đơn trị]] và tính ngoại diên của hàm (@thm:uafe-funext). Bạn cần Chương 6: [[suspension-type|phép treo]], [[join-of-types|phép nối]] và [[flattening-lemma|bổ đề làm phẳng]] (@thm:hits-flattening). Bạn cần Chương 7: các [[connected-type|kiểu liên thông]], các [[connected-map|ánh xạ liên thông]] và các thương tập hợp (@thm:trnc-connected-induction, @def:trnc-quotient). Bạn cần Chương 8: các [[homotopy-group-of-type|nhóm đồng luân của một kiểu]] (@prop:scir-groups) và [[universal-cover-of-circle|phủ phổ dụng của đường tròn]] (@thm:scir-loops). Từ A3, bạn cần các [[group-action|tác động nhóm]] và các quỹ đạo của chúng (@def:act-action, @thm:act-burnside). Từ G5, bạn cần các [[covering-space|không gian phủ]] (@thm:covr-classification) và bất biến Hopf (@thm:cup-hopf-map) để so sánh, và cho một bài tập về các không gian.
