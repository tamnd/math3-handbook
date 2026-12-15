---
title: Tóm tắt
source: content/F1-proofs/12-lean-proofs/summary.md
source_hash: "5ca2e203"
translator: agent
reviewed_by: ""
---

- Để đọc một chứng minh, hãy tìm mục tiêu, tìm kế hoạch, kiểm tra từng bước, và thử các bước trên một ví dụ. Một chứng minh là một cây mục tiêu: mỗi bước thay một mục tiêu bằng các mục tiêu đơn giản hơn, và chứng minh hoàn tất khi mỗi lá là một định nghĩa, một tiên đề hoặc một định lý đã được chứng minh.
- Một chứng minh viết tốt nêu rõ nó chứng minh điều gì, đặt tên cho mỗi đối tượng trước khi dùng, nêu lý do cho mỗi bước không hiển nhiên với người đọc của nó, và cho biết nó kết thúc ở đâu. Các từ “cho”, “giả sử”, “khi đó”, “do đó” và “vậy” mỗi từ có một việc riêng.
- Năm lỗi hay gặp là: chứng minh mệnh đề đảo hoặc bắt đầu từ khẳng định, thiếu một trường hợp, lượng từ sai thứ tự, chia cho 0, và lập luận vòng quanh. Kiểm tra các ví dụ là thử một khẳng định, nhưng nó chỉ chứng minh được một khẳng định về hữu hạn trường hợp.
- Một tactic thay đổi mục tiêu của một chứng minh Lean (@def:tactic). Các tactic `intro`, `apply`, `exact`, `rw`, `simp`, `induction`, `rcases`, `use`, `constructor`, `omega` và `decide` mỗi tactic thực hiện một bước của một chứng minh trên giấy. Infoview cho thấy ngữ cảnh và mục tiêu sau mỗi tactic.
- Mathlib đặt tên một bổ đề theo mệnh đề của nó. Để tìm một bổ đề, hãy đoán tên của nó và thử bằng `#check`, hỏi `exact?` hoặc `apply?`, hoặc tìm trong tài liệu.
- Lean kiểm tra mỗi bước của một chứng minh, và `#print axioms` cho thấy chứng minh có dùng `sorry` hay không. Lean không kiểm tra rằng một mệnh đề nói đúng điều mà tên của nó hay tác giả của nó muốn nói. Hãy kiểm tra rằng các giả thiết có thể đồng thời đúng, rằng phép trừ và phép chia hoạt động như trên giấy, và rằng các định nghĩa khớp với các định nghĩa thông thường.
