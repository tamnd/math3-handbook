---
title: Không gian tôpô và cơ sở
source: content/G1-topology/01-spaces-and-bases/index.md
source_hash: "72ab5d79"
translator: agent
reviewed_by: ""
---

Trong N3, một tập của một không gian mêtric là mở khi mỗi điểm của nó là tâm của một hình cầu nằm trong tập đó. Các tập mở này tuân theo ba quy tắc: tập rỗng và cả không gian là mở, mỗi hợp của các tập mở là mở, và mỗi giao hữu hạn của các tập mở là mở (@thm:mtop-open-set-algebra). Nhiều kết quả của N3, Chương 2 dùng các quy tắc này và không bao giờ dùng đến khoảng cách.

::: figure fig:tsp-opening {fig=g1-tsp-opening width=0.8}
Các tôpô trên ba điểm, sai khác một phép đổi tên các điểm. Hình màu xám là cả không gian, và mỗi đường viền màu là một tập mở khác tập rỗng và cả không gian. Dưới mỗi hình vẽ là số tôpô có hình dạng đó. Chín số này cộng lại bằng 29.
:::

Chương này lấy ba quy tắc đó làm tiên đề. Một tôpô trên một tập là một họ tập con tuân theo chúng, và các phần tử của họ là các tập mở. Có những tôpô không đến từ mêtric nào. Trên một tập hữu hạn, ta có thể liệt kê và đếm các tôpô, như trong @fig:tsp-opening. Chương định nghĩa tập đóng, bao đóng, lân cận và giới hạn của dãy trong bối cảnh này, và chỉ ra cách một họ tập nhỏ, một cơ sở hay một tiền cơ sở, xác định một tôpô.

## Mục tiêu

Sau chương này bạn có thể:

- kiểm tra các tiên đề của một tôpô, và làm việc với tôpô rời rạc, tôpô thô, tôpô đối hữu hạn, tôpô đối đếm được và tôpô thứ tự;
- tìm bao đóng, phần trong, biên và các điểm giới hạn của một tập;
- mô tả một tôpô bằng các tập đóng, toán tử bao đóng, các lân cận hay một cơ sở của nó;
- so sánh hai tôpô qua các cơ sở của chúng;
- đưa ra một không gian trong đó dãy không tìm được bao đóng của một tập;
- đếm các tôpô trên một tập hữu hạn nhỏ bằng máy tính.

## Kiến thức cần có

Từ N3, Chương 2 bạn cần tập mở và tập đóng của một không gian mêtric, điểm giới hạn, phần trong, bao đóng và biên, và giới hạn của dãy (@def:mtop-open-set, @thm:mtop-open-set-algebra, @def:mtop-closed-set, @def:mtop-limit-point, @def:mtop-closure, @thm:mtop-closure-limits, @def:mtop-limit, @thm:mtop-closed-sequential). Từ F1 bạn cần phần bù và các luật De Morgan, tập đếm được và thứ tự toàn phần (@def:complement, @prop:sets-de-morgan-families, @def:countable, @def:total-order). @sec:tsp-subbases dùng các số thứ tự của F3, Chương 3 (@def:wo-ordinal, @def:wo-successor, @def:wo-limit).
