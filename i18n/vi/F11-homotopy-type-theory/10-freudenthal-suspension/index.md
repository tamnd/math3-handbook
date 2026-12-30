---
title: "Định lý treo Freudenthal"
source: content/F11-homotopy-type-theory/10-freudenthal-suspension/index.md
source_hash: "cee7d486"
translator: agent
reviewed_by: ""
---

Phép treo của một kiểu có điểm gốc $X$ có một vòng cho mỗi điểm của $X$. Vòng này xuất phát từ cực bắc, đi xuống dọc theo kinh tuyến của điểm đó, rồi đi ngược lên dọc theo kinh tuyến của điểm gốc. Định lý Freudenthal nói rằng ánh xạ $X \to \Omega \Sigma X$ này gần như là một tương đương khi $X$ có tính liên thông cao. Nếu $X$ là $n$-liên thông thì ánh xạ này là $2n$-liên thông, nên nó giữ nguyên các nhóm đồng luân cho tới khoảng gấp đôi bậc liên thông. Với các mặt cầu, điều này cho $\pi_k(S^n) \cong \pi_{k+1}(S^{n+1})$ với $k \le 2n - 2$, và do đó $\pi_n(S^n) \cong \mathbb{Z}$ với mọi $n \ge 1$. @fig:freu-table cho thấy quy luật trong các nhóm đã biết mà định lý này giải thích.

::: figure fig:freu-table {fig=f11-freu-table width=0.85}
Các nhóm $\pi_k(S^n)$ với $1 \le k \le 8$ và $1 \le n \le 6$. Phía dưới đường chéo $k = n$, mọi nhóm đều là $0$. Mỗi dải chéo ứng với một thân, tức là các nhóm có cùng hiệu $k - n$. Các ô được tô màu thỏa mãn $k \le 2n - 2$. Tại các ô ấy, nhóm đẳng cấu với nhóm tiếp theo khi đi xuống dọc theo dải, nếu bảng có nhóm đó.
:::

## Mục tiêu

Học xong chương này, bạn có thể:

- định nghĩa ánh xạ đơn vị của phép treo $\sigma$ và phát biểu định lý treo Freudenthal cho các kiểu;
- mở rộng một ánh xạ đã cho trên hai trục của một tích các kiểu liên thông, và nói các giá trị của nó phải chặt cụt tới mức nào;
- dựng một họ mã trên các đường của một phép treo bằng tính đơn trị và quy nạp trên phép treo;
- chứng minh rằng $\sigma$ là $2n$-liên thông khi kiểu là $n$-liên thông;
- tính miền mà trong đó $\pi_k(S^n) \to \pi_{k+1}(S^{n+1})$ là một đẳng cấu, và chứng minh $\pi_n(S^n) \cong \mathbb{Z}$ và $\pi_3(S^2) \cong \mathbb{Z}$;
- nói rõ trong bảng các nhóm đồng luân của các mặt cầu, cuốn sách này chứng minh những nhóm nào cho các kiểu và chỉ trích dẫn những nhóm nào.

## Kiến thức cần có

Bạn cần Chương 2: các [[pointed-type|kiểu có điểm gốc]], các [[loop-space-of-type|không gian vòng]] (@def:pths-loops), phép vận chuyển trong các họ đường (@thm:pths-transport-paths) và các đường trong một kiểu $\Sigma$ (@thm:pths-sigma-paths). Bạn cần Chương 3: [[homotopy-fibre-of-map|thớ đồng luân của một ánh xạ]] và các tương đương theo từng thớ (@thm:eqvt-total). Bạn cần Chương 4: [[univalence-axiom|tiên đề đơn trị]] và phép vận chuyển dọc theo $\mathrm{ua}$ (@lem:uafe-transport-ua). Bạn cần Chương 6: [[suspension-type|phép treo]], các [[sphere-type|mặt cầu]], ánh xạ của @thm:hits-suspension-loops và các đường nằm trên một đường trong một họ kiểu hàm (@lem:hits-over-functions). Bạn cần Chương 7: các [[connected-type|kiểu liên thông]], các [[connected-map|ánh xạ liên thông]] và quy nạp dọc theo một ánh xạ liên thông (@thm:trnc-connected-induction, @lem:trnc-precompose). Bạn cần Chương 8: các [[homotopy-group-of-type|nhóm đồng luân của một kiểu]] (@prop:scir-groups) và các vòng của đường tròn (@thm:scir-loops). Bạn cần Chương 9: [[long-exact-sequence-of-types|dãy khớp dài]], tác động của các ánh xạ liên thông trên các nhóm đồng luân (@prop:hfib-connected-map) và [[hopf-fibration-type|phân thớ Hopf]] (@cor:hfib-sphere-groups).
