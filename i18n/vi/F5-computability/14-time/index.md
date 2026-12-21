---
title: "Thời gian: cầu nối tới P, NP và định lý Cook-Levin"
source: content/F5-computability/14-time/index.md
source_hash: "2840840e"
translator: agent
reviewed_by: ""
---

Mười ba chương đầu hỏi liệu một bài toán có giải được bằng một chương trình hay không. Chương này hỏi chương trình đó cần bao nhiêu bước, và lý thuyết tính được chuyển thành lý thuyết độ phức tạp (@fig:pnp-opening).

::: figure fig:pnp-opening {fig=f5-pnp-opening width=1.0}
Mỗi khái niệm của lý thuyết tính được có một bản sao bị chặn đa thức: các tập quyết định được và P, các tập c.e. và NP, tập dừng $K$ và SAT, các phép quy dẫn nhiều-một và các phép quy dẫn trong thời gian đa thức.
:::

Câu trả lời chỉ phụ thuộc vào máy sai khác một đa thức, và bảng trong định lý Church, khi được cắt xuống kích thước đa thức, chứng minh định lý Cook-Levin. Gói Go là `examples/F5/time`.

## Mục tiêu

Sau chương này bạn có thể:

- định nghĩa thời gian, và chứng minh rằng nhiều băng và các chương trình thanh ghi làm nó thay đổi nhiều nhất một đa thức;
- chỉ ra rằng bài toán dừng bị chặn thuộc P khi cận viết trong hệ đơn phân và không thuộc P khi cận viết trong hệ nhị phân;
- mô tả NP như các tập $\Sigma_1$ bị chặn đa thức;
- viết một lần chạy $T$ bước thành một công thức CNF, và từ đó chứng minh định lý Cook-Levin;
- giải thích vì sao các chứng minh tương đối hóa được không thể phân xử P với NP.

## Kiến thức cần có

Máy Turing một chiều và nhiều băng (@thm:turm-one-way, @thm:turm-multitape), bài toán dừng (@thm:halt-halting), bảng của Church (@prop:rice-tableau-sentence) và máy có lời sấm (@def:ahier-oracle). Từ F2: bài toán thỏa được và DPLL (@def:bool-sat, @alg:bool-dpll), và số học Presburger (@thm:pa-presburger-complete).
