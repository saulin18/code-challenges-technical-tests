from enum import Enum
from dataclasses import dataclass, field
import random

class Role(Enum):
    FOLLOWER = "follower"
    CANDIDATE = "candidate"
    LEADER = "leader"

@dataclass
class LogEntry:
    term: int
    command: str

@dataclass
class RaftNode:
    node_id: int
    role: Role = Role.FOLLOWER
    current_term: int = 0
    voted_for: int | None = None
    log: list[LogEntry] = field(default_factory=list)
    commit_index: int = -1
    leader_id: int | None = None

    def start_election(self):
        """Candidate requests votes from other nodes."""
        self.role = Role.CANDIDATE
        self.current_term += 1
        self.voted_for = self.node_id
        # In real implementation: send RequestVote RPCs to all nodes
        print(f"  Node {self.node_id}: starting election for term {self.current_term}")

    def receive_vote_request(self, candidate_id: int, candidate_term: int) -> bool:
        """Decide whether to vote for a candidate."""
        if candidate_term < self.current_term:
            return False
        if candidate_term > self.current_term:
            self.current_term = candidate_term
            self.role = Role.FOLLOWER
        if self.voted_for is None or self.voted_for == candidate_id:
            self.voted_for = candidate_id
            return True
        return False

    def become_leader(self):
        """Won election — become leader."""
        self.role = Role.LEADER
        self.leader_id = self.node_id
        print(f"  Node {self.node_id}: became LEADER for term {self.current_term}")

    def append_entry(self, command: str):
        """Leader appends entry to log, replicates to followers."""
        if self.role != Role.LEADER:
            raise ValueError("Only leader can append entries")
        entry = LogEntry(term=self.current_term, command=command)
        self.log.append(entry)
        # In real implementation: send AppendEntries RPCs to followers
        # Commit when majority acknowledges
        print(f"  Leader: appending '{command}' (log size: {len(self.log)})")