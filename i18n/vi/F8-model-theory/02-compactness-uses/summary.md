---
title: "Tóm tắt"
source: content/F8-model-theory/02-compactness-uses/summary.md
source_hash: "0162060b"
translator: agent
reviewed_by: ""
---

- Một chứng minh bằng tính compact có bốn bước: các ký hiệu mới, các câu, một phần hữu hạn, một mô hình của phần hữu hạn. Nó cho sự tồn tại, nhưng không cho cách xây dựng nào và không cho cận nào.
- Một đồ thị có một cách tô $k$ màu nếu các đồ thị con cảm sinh hữu hạn của nó có một cách tô như vậy (@thm:cpct-de-bruijn-erdos). Mỗi thứ tự bộ phận mở rộng được thành một thứ tự tuyến tính (@thm:cpct-order-extension).
- Một nhóm là sắp thứ tự được nếu các nhóm con hữu hạn sinh của nó sắp thứ tự được (@prop:cpct-order-local). Một nhóm abel là sắp thứ tự được khi và chỉ khi nó không xoắn (@thm:cpct-levi), nhưng nhóm với $a^{-1}ba = b^{-1}$ thì không xoắn mà không sắp thứ tự được (@ex:cpct-klein).
- Các mô hình của $T_\forall$ là các cấu trúc con của các mô hình của $T$ (@thm:cpct-universal-part). Lý thuyết $T$ có các tiên đề phổ dụng khi và chỉ khi các mô hình của nó đóng đối với cấu trúc con (@thm:cpct-los-tarski), và có các tiên đề $\forall\exists$ khi và chỉ khi các mô hình ấy đóng đối với hợp của xích (@thm:cpct-chang-los-suszko).
- Hai cấu trúc khớp nhau trên một phần chung $A$ có một cấu trúc hợp nhất sơ cấp trên $A$ (@thm:cpct-amalgamation). Nếu hai lý thuyết đều có mô hình và cùng kéo theo một lý thuyết đầy đủ của ngôn ngữ chung, thì chúng có một mô hình chung (@thm:cpct-robinson).
- Nếu $\sigma \models \tau$, thì có một câu nội suy trong ngôn ngữ chung (@thm:cpct-craig). Vậy một vị từ được định nghĩa ẩn thì có một định nghĩa tường minh (@thm:cpct-beth). Phép cộng không định nghĩa được từ hàm kế tiếp và thứ tự (@ex:cpct-sum).
- Mỗi cách tô các tập con $k$ phần tử của một tập vô hạn bằng hữu hạn màu có một tập thuần nhất vô hạn (@thm:cpct-infinite-ramsey), và dạng hữu hạn suy ra từ đó (@cor:cpct-finite-ramsey).
- Ở gần mỗi dãy vô hạn có một dãy không phân biệt được với kiểu thứ tự tùy ý, trong một mở rộng sơ cấp (@thm:cpct-indiscernibles).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
|---|---|---|
| $T_\forall$ | tập các câu phổ dụng suy ra từ $T$ | 2.4 |
| $T_{\forall\exists}$ | tập các câu $\forall\exists$ suy ra từ $T$ | 2.5 |
| $[X]^k$ | tập các tập con của $X$ có $k$ phần tử | 2.8 |
