(define (domain depots)
  (:requirements :strips :conditional-effects :action-costs)

  (:predicates
    (observed_pick_ball1_rooma_left)
    (observed_move_rooma_roomb)
    (at ?obj ?loc)
    (on ?x ?y)
    (clear ?x)

    (available ?hoist)

    (lifting ?hoist ?crate)
  )

  

(:functions
    (total-cost)
)

(:action pickup
    :parameters (?crate ?loc ?hoist)
    :precondition (and
      (at ?crate ?loc)
      (clear ?crate)
      (available ?hoist)
    )
    :effect (and
      (lifting ?hoist ?crate)
      (not (at ?crate ?loc))
      (not (available ?hoist))
    )
  )

  (:action drop
    :parameters (?crate ?loc ?hoist)
    :precondition (lifting ?hoist ?crate)
    :effect (and
      (at ?crate ?loc)
      (available ?hoist)
      (not (lifting ?hoist ?crate))
    )
  )

  (:action stack
    :parameters (?crate1 ?crate2 ?hoist)
    :precondition (and
      (lifting ?hoist ?crate1)
      (clear ?crate2)
    )
    :effect (and
      (on ?crate1 ?crate2)
      (clear ?crate1)
      (available ?hoist)
      (not (lifting ?hoist ?crate1))
      (not (clear ?crate2))
    )
  )


(:action observe_pick
 :parameters (?obj ?room ?gripper)
 :precondition (and
     (ball ?obj)
     (room ?room)
     (gripper ?gripper)
     (at ?obj ?room)
     (free ?gripper)
 )
 :effect (and
     (observed_pick_ball1_rooma_left)
     (increase (total-cost) 1)
 )
)

(:action observe_move
 :parameters (?from ?to)
 :precondition (and
     (room ?from)
     (room ?to)
     (observed_pick_ball1_rooma_left)
     (at-robby ?from)
 )
 :effect (and
     (observed_move_rooma_roomb)
     (increase (total-cost) 1)
 )
)


)