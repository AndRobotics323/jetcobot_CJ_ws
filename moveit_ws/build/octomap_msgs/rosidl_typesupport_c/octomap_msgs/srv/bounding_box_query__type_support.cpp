// generated from rosidl_typesupport_c/resource/idl__type_support.cpp.em
// with input from octomap_msgs:srv/BoundingBoxQuery.idl
// generated code does not contain a copyright notice

#include "cstddef"
#include "rosidl_runtime_c/message_type_support_struct.h"
#include "octomap_msgs/srv/detail/bounding_box_query__struct.h"
#include "octomap_msgs/srv/detail/bounding_box_query__type_support.h"
#include "octomap_msgs/srv/detail/bounding_box_query__functions.h"
#include "rosidl_typesupport_c/identifier.h"
#include "rosidl_typesupport_c/message_type_support_dispatch.h"
#include "rosidl_typesupport_c/type_support_map.h"
#include "rosidl_typesupport_c/visibility_control.h"
#include "rosidl_typesupport_interface/macros.h"

namespace octomap_msgs
{

namespace srv
{

namespace rosidl_typesupport_c
{

typedef struct _BoundingBoxQuery_Request_type_support_ids_t
{
  const char * typesupport_identifier[2];
} _BoundingBoxQuery_Request_type_support_ids_t;

static const _BoundingBoxQuery_Request_type_support_ids_t _BoundingBoxQuery_Request_message_typesupport_ids = {
  {
    "rosidl_typesupport_fastrtps_c",  // ::rosidl_typesupport_fastrtps_c::typesupport_identifier,
    "rosidl_typesupport_introspection_c",  // ::rosidl_typesupport_introspection_c::typesupport_identifier,
  }
};

typedef struct _BoundingBoxQuery_Request_type_support_symbol_names_t
{
  const char * symbol_name[2];
} _BoundingBoxQuery_Request_type_support_symbol_names_t;

#define STRINGIFY_(s) #s
#define STRINGIFY(s) STRINGIFY_(s)

static const _BoundingBoxQuery_Request_type_support_symbol_names_t _BoundingBoxQuery_Request_message_typesupport_symbol_names = {
  {
    STRINGIFY(ROSIDL_TYPESUPPORT_INTERFACE__MESSAGE_SYMBOL_NAME(rosidl_typesupport_fastrtps_c, octomap_msgs, srv, BoundingBoxQuery_Request)),
    STRINGIFY(ROSIDL_TYPESUPPORT_INTERFACE__MESSAGE_SYMBOL_NAME(rosidl_typesupport_introspection_c, octomap_msgs, srv, BoundingBoxQuery_Request)),
  }
};

typedef struct _BoundingBoxQuery_Request_type_support_data_t
{
  void * data[2];
} _BoundingBoxQuery_Request_type_support_data_t;

static _BoundingBoxQuery_Request_type_support_data_t _BoundingBoxQuery_Request_message_typesupport_data = {
  {
    0,  // will store the shared library later
    0,  // will store the shared library later
  }
};

static const type_support_map_t _BoundingBoxQuery_Request_message_typesupport_map = {
  2,
  "octomap_msgs",
  &_BoundingBoxQuery_Request_message_typesupport_ids.typesupport_identifier[0],
  &_BoundingBoxQuery_Request_message_typesupport_symbol_names.symbol_name[0],
  &_BoundingBoxQuery_Request_message_typesupport_data.data[0],
};

static const rosidl_message_type_support_t BoundingBoxQuery_Request_message_type_support_handle = {
  rosidl_typesupport_c__typesupport_identifier,
  reinterpret_cast<const type_support_map_t *>(&_BoundingBoxQuery_Request_message_typesupport_map),
  rosidl_typesupport_c__get_message_typesupport_handle_function,
  &octomap_msgs__srv__BoundingBoxQuery_Request__get_type_hash,
  &octomap_msgs__srv__BoundingBoxQuery_Request__get_type_description,
  &octomap_msgs__srv__BoundingBoxQuery_Request__get_type_description_sources,
};

}  // namespace rosidl_typesupport_c

}  // namespace srv

}  // namespace octomap_msgs

#ifdef __cplusplus
extern "C"
{
#endif

const rosidl_message_type_support_t *
ROSIDL_TYPESUPPORT_INTERFACE__MESSAGE_SYMBOL_NAME(rosidl_typesupport_c, octomap_msgs, srv, BoundingBoxQuery_Request)() {
  return &::octomap_msgs::srv::rosidl_typesupport_c::BoundingBoxQuery_Request_message_type_support_handle;
}

#ifdef __cplusplus
}
#endif

// already included above
// #include "cstddef"
// already included above
// #include "rosidl_runtime_c/message_type_support_struct.h"
// already included above
// #include "octomap_msgs/srv/detail/bounding_box_query__struct.h"
// already included above
// #include "octomap_msgs/srv/detail/bounding_box_query__type_support.h"
// already included above
// #include "octomap_msgs/srv/detail/bounding_box_query__functions.h"
// already included above
// #include "rosidl_typesupport_c/identifier.h"
// already included above
// #include "rosidl_typesupport_c/message_type_support_dispatch.h"
// already included above
// #include "rosidl_typesupport_c/type_support_map.h"
// already included above
// #include "rosidl_typesupport_c/visibility_control.h"
// already included above
// #include "rosidl_typesupport_interface/macros.h"

namespace octomap_msgs
{

namespace srv
{

namespace rosidl_typesupport_c
{

typedef struct _BoundingBoxQuery_Response_type_support_ids_t
{
  const char * typesupport_identifier[2];
} _BoundingBoxQuery_Response_type_support_ids_t;

static const _BoundingBoxQuery_Response_type_support_ids_t _BoundingBoxQuery_Response_message_typesupport_ids = {
  {
    "rosidl_typesupport_fastrtps_c",  // ::rosidl_typesupport_fastrtps_c::typesupport_identifier,
    "rosidl_typesupport_introspection_c",  // ::rosidl_typesupport_introspection_c::typesupport_identifier,
  }
};

typedef struct _BoundingBoxQuery_Response_type_support_symbol_names_t
{
  const char * symbol_name[2];
} _BoundingBoxQuery_Response_type_support_symbol_names_t;

#define STRINGIFY_(s) #s
#define STRINGIFY(s) STRINGIFY_(s)

static const _BoundingBoxQuery_Response_type_support_symbol_names_t _BoundingBoxQuery_Response_message_typesupport_symbol_names = {
  {
    STRINGIFY(ROSIDL_TYPESUPPORT_INTERFACE__MESSAGE_SYMBOL_NAME(rosidl_typesupport_fastrtps_c, octomap_msgs, srv, BoundingBoxQuery_Response)),
    STRINGIFY(ROSIDL_TYPESUPPORT_INTERFACE__MESSAGE_SYMBOL_NAME(rosidl_typesupport_introspection_c, octomap_msgs, srv, BoundingBoxQuery_Response)),
  }
};

typedef struct _BoundingBoxQuery_Response_type_support_data_t
{
  void * data[2];
} _BoundingBoxQuery_Response_type_support_data_t;

static _BoundingBoxQuery_Response_type_support_data_t _BoundingBoxQuery_Response_message_typesupport_data = {
  {
    0,  // will store the shared library later
    0,  // will store the shared library later
  }
};

static const type_support_map_t _BoundingBoxQuery_Response_message_typesupport_map = {
  2,
  "octomap_msgs",
  &_BoundingBoxQuery_Response_message_typesupport_ids.typesupport_identifier[0],
  &_BoundingBoxQuery_Response_message_typesupport_symbol_names.symbol_name[0],
  &_BoundingBoxQuery_Response_message_typesupport_data.data[0],
};

static const rosidl_message_type_support_t BoundingBoxQuery_Response_message_type_support_handle = {
  rosidl_typesupport_c__typesupport_identifier,
  reinterpret_cast<const type_support_map_t *>(&_BoundingBoxQuery_Response_message_typesupport_map),
  rosidl_typesupport_c__get_message_typesupport_handle_function,
  &octomap_msgs__srv__BoundingBoxQuery_Response__get_type_hash,
  &octomap_msgs__srv__BoundingBoxQuery_Response__get_type_description,
  &octomap_msgs__srv__BoundingBoxQuery_Response__get_type_description_sources,
};

}  // namespace rosidl_typesupport_c

}  // namespace srv

}  // namespace octomap_msgs

#ifdef __cplusplus
extern "C"
{
#endif

const rosidl_message_type_support_t *
ROSIDL_TYPESUPPORT_INTERFACE__MESSAGE_SYMBOL_NAME(rosidl_typesupport_c, octomap_msgs, srv, BoundingBoxQuery_Response)() {
  return &::octomap_msgs::srv::rosidl_typesupport_c::BoundingBoxQuery_Response_message_type_support_handle;
}

#ifdef __cplusplus
}
#endif

// already included above
// #include "cstddef"
// already included above
// #include "rosidl_runtime_c/message_type_support_struct.h"
// already included above
// #include "octomap_msgs/srv/detail/bounding_box_query__struct.h"
// already included above
// #include "octomap_msgs/srv/detail/bounding_box_query__type_support.h"
// already included above
// #include "octomap_msgs/srv/detail/bounding_box_query__functions.h"
// already included above
// #include "rosidl_typesupport_c/identifier.h"
// already included above
// #include "rosidl_typesupport_c/message_type_support_dispatch.h"
// already included above
// #include "rosidl_typesupport_c/type_support_map.h"
// already included above
// #include "rosidl_typesupport_c/visibility_control.h"
// already included above
// #include "rosidl_typesupport_interface/macros.h"

namespace octomap_msgs
{

namespace srv
{

namespace rosidl_typesupport_c
{

typedef struct _BoundingBoxQuery_Event_type_support_ids_t
{
  const char * typesupport_identifier[2];
} _BoundingBoxQuery_Event_type_support_ids_t;

static const _BoundingBoxQuery_Event_type_support_ids_t _BoundingBoxQuery_Event_message_typesupport_ids = {
  {
    "rosidl_typesupport_fastrtps_c",  // ::rosidl_typesupport_fastrtps_c::typesupport_identifier,
    "rosidl_typesupport_introspection_c",  // ::rosidl_typesupport_introspection_c::typesupport_identifier,
  }
};

typedef struct _BoundingBoxQuery_Event_type_support_symbol_names_t
{
  const char * symbol_name[2];
} _BoundingBoxQuery_Event_type_support_symbol_names_t;

#define STRINGIFY_(s) #s
#define STRINGIFY(s) STRINGIFY_(s)

static const _BoundingBoxQuery_Event_type_support_symbol_names_t _BoundingBoxQuery_Event_message_typesupport_symbol_names = {
  {
    STRINGIFY(ROSIDL_TYPESUPPORT_INTERFACE__MESSAGE_SYMBOL_NAME(rosidl_typesupport_fastrtps_c, octomap_msgs, srv, BoundingBoxQuery_Event)),
    STRINGIFY(ROSIDL_TYPESUPPORT_INTERFACE__MESSAGE_SYMBOL_NAME(rosidl_typesupport_introspection_c, octomap_msgs, srv, BoundingBoxQuery_Event)),
  }
};

typedef struct _BoundingBoxQuery_Event_type_support_data_t
{
  void * data[2];
} _BoundingBoxQuery_Event_type_support_data_t;

static _BoundingBoxQuery_Event_type_support_data_t _BoundingBoxQuery_Event_message_typesupport_data = {
  {
    0,  // will store the shared library later
    0,  // will store the shared library later
  }
};

static const type_support_map_t _BoundingBoxQuery_Event_message_typesupport_map = {
  2,
  "octomap_msgs",
  &_BoundingBoxQuery_Event_message_typesupport_ids.typesupport_identifier[0],
  &_BoundingBoxQuery_Event_message_typesupport_symbol_names.symbol_name[0],
  &_BoundingBoxQuery_Event_message_typesupport_data.data[0],
};

static const rosidl_message_type_support_t BoundingBoxQuery_Event_message_type_support_handle = {
  rosidl_typesupport_c__typesupport_identifier,
  reinterpret_cast<const type_support_map_t *>(&_BoundingBoxQuery_Event_message_typesupport_map),
  rosidl_typesupport_c__get_message_typesupport_handle_function,
  &octomap_msgs__srv__BoundingBoxQuery_Event__get_type_hash,
  &octomap_msgs__srv__BoundingBoxQuery_Event__get_type_description,
  &octomap_msgs__srv__BoundingBoxQuery_Event__get_type_description_sources,
};

}  // namespace rosidl_typesupport_c

}  // namespace srv

}  // namespace octomap_msgs

#ifdef __cplusplus
extern "C"
{
#endif

const rosidl_message_type_support_t *
ROSIDL_TYPESUPPORT_INTERFACE__MESSAGE_SYMBOL_NAME(rosidl_typesupport_c, octomap_msgs, srv, BoundingBoxQuery_Event)() {
  return &::octomap_msgs::srv::rosidl_typesupport_c::BoundingBoxQuery_Event_message_type_support_handle;
}

#ifdef __cplusplus
}
#endif

// already included above
// #include "cstddef"
#include "rosidl_runtime_c/service_type_support_struct.h"
// already included above
// #include "octomap_msgs/srv/detail/bounding_box_query__type_support.h"
// already included above
// #include "rosidl_typesupport_c/identifier.h"
#include "rosidl_typesupport_c/service_type_support_dispatch.h"
// already included above
// #include "rosidl_typesupport_c/type_support_map.h"
// already included above
// #include "rosidl_typesupport_interface/macros.h"
#include "service_msgs/msg/service_event_info.h"
#include "builtin_interfaces/msg/time.h"

namespace octomap_msgs
{

namespace srv
{

namespace rosidl_typesupport_c
{
typedef struct _BoundingBoxQuery_type_support_ids_t
{
  const char * typesupport_identifier[2];
} _BoundingBoxQuery_type_support_ids_t;

static const _BoundingBoxQuery_type_support_ids_t _BoundingBoxQuery_service_typesupport_ids = {
  {
    "rosidl_typesupport_fastrtps_c",  // ::rosidl_typesupport_fastrtps_c::typesupport_identifier,
    "rosidl_typesupport_introspection_c",  // ::rosidl_typesupport_introspection_c::typesupport_identifier,
  }
};

typedef struct _BoundingBoxQuery_type_support_symbol_names_t
{
  const char * symbol_name[2];
} _BoundingBoxQuery_type_support_symbol_names_t;

#define STRINGIFY_(s) #s
#define STRINGIFY(s) STRINGIFY_(s)

static const _BoundingBoxQuery_type_support_symbol_names_t _BoundingBoxQuery_service_typesupport_symbol_names = {
  {
    STRINGIFY(ROSIDL_TYPESUPPORT_INTERFACE__SERVICE_SYMBOL_NAME(rosidl_typesupport_fastrtps_c, octomap_msgs, srv, BoundingBoxQuery)),
    STRINGIFY(ROSIDL_TYPESUPPORT_INTERFACE__SERVICE_SYMBOL_NAME(rosidl_typesupport_introspection_c, octomap_msgs, srv, BoundingBoxQuery)),
  }
};

typedef struct _BoundingBoxQuery_type_support_data_t
{
  void * data[2];
} _BoundingBoxQuery_type_support_data_t;

static _BoundingBoxQuery_type_support_data_t _BoundingBoxQuery_service_typesupport_data = {
  {
    0,  // will store the shared library later
    0,  // will store the shared library later
  }
};

static const type_support_map_t _BoundingBoxQuery_service_typesupport_map = {
  2,
  "octomap_msgs",
  &_BoundingBoxQuery_service_typesupport_ids.typesupport_identifier[0],
  &_BoundingBoxQuery_service_typesupport_symbol_names.symbol_name[0],
  &_BoundingBoxQuery_service_typesupport_data.data[0],
};

static const rosidl_service_type_support_t BoundingBoxQuery_service_type_support_handle = {
  rosidl_typesupport_c__typesupport_identifier,
  reinterpret_cast<const type_support_map_t *>(&_BoundingBoxQuery_service_typesupport_map),
  rosidl_typesupport_c__get_service_typesupport_handle_function,
  &BoundingBoxQuery_Request_message_type_support_handle,
  &BoundingBoxQuery_Response_message_type_support_handle,
  &BoundingBoxQuery_Event_message_type_support_handle,
  ROSIDL_TYPESUPPORT_INTERFACE__SERVICE_CREATE_EVENT_MESSAGE_SYMBOL_NAME(
    rosidl_typesupport_c,
    octomap_msgs,
    srv,
    BoundingBoxQuery
  ),
  ROSIDL_TYPESUPPORT_INTERFACE__SERVICE_DESTROY_EVENT_MESSAGE_SYMBOL_NAME(
    rosidl_typesupport_c,
    octomap_msgs,
    srv,
    BoundingBoxQuery
  ),
  &octomap_msgs__srv__BoundingBoxQuery__get_type_hash,
  &octomap_msgs__srv__BoundingBoxQuery__get_type_description,
  &octomap_msgs__srv__BoundingBoxQuery__get_type_description_sources,
};

}  // namespace rosidl_typesupport_c

}  // namespace srv

}  // namespace octomap_msgs

#ifdef __cplusplus
extern "C"
{
#endif

const rosidl_service_type_support_t *
ROSIDL_TYPESUPPORT_INTERFACE__SERVICE_SYMBOL_NAME(rosidl_typesupport_c, octomap_msgs, srv, BoundingBoxQuery)() {
  return &::octomap_msgs::srv::rosidl_typesupport_c::BoundingBoxQuery_service_type_support_handle;
}

#ifdef __cplusplus
}
#endif
